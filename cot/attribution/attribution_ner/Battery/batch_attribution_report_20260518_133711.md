
============================================================
Batch Attribution Analysis Report
============================================================

[Per-Period Objective Summary] (30 periods)
  20251101: objective_diff=-3,580.17, top_constraint=R125, worst_forecast=P_E_hat
  20251102: objective_diff=-3,257.45, top_constraint=R440, worst_forecast=P_E_hat
  20251103: objective_diff=+2,811.41, top_constraint=R580, worst_forecast=P_E_hat
  20251104: objective_diff=-2,041.81, top_constraint=R151, worst_forecast=P_E_hat
  20251105: objective_diff=-5,730.17, top_constraint=R470, worst_forecast=P_E_hat
  20251106: objective_diff=-2,776.61, top_constraint=R260, worst_forecast=P_E_hat
  20251107: objective_diff=-1,606.26, top_constraint=R255, worst_forecast=P_E_hat
  20251108: objective_diff=-216.34, top_constraint=R340, worst_forecast=P_E_hat
  20251109: objective_diff=-3,671.69, top_constraint=R507, worst_forecast=P_E_hat
  20251110: objective_diff=-4,620.58, top_constraint=R370, worst_forecast=P_E_hat
  20251111: objective_diff=-3,782.70, top_constraint=R149, worst_forecast=P_E_hat
  20251112: objective_diff=-2,310.01, top_constraint=R103, worst_forecast=P_E_hat
  20251113: objective_diff=-2,427.72, top_constraint=R450, worst_forecast=P_E_hat
  20251114: objective_diff=+697.49, top_constraint=R420, worst_forecast=P_E_hat
  20251115: objective_diff=-2,843.26, top_constraint=R340, worst_forecast=P_E_hat
  20251116: objective_diff=+1,800.10, top_constraint=R470, worst_forecast=P_E_hat
  20251117: objective_diff=-3,304.79, top_constraint=R145, worst_forecast=P_E_hat
  20251118: objective_diff=+14.79, top_constraint=R143, worst_forecast=P_E_hat
  20251119: objective_diff=+902.88, top_constraint=R340, worst_forecast=P_E_hat
  20251120: objective_diff=-402.98, top_constraint=R390, worst_forecast=P_E_hat
  20251121: objective_diff=+484.25, top_constraint=R330, worst_forecast=P_E_hat
  20251122: objective_diff=+814.52, top_constraint=R400, worst_forecast=P_E_hat
  20251123: objective_diff=-1,835.00, top_constraint=R448, worst_forecast=P_E_hat
  20251124: objective_diff=+15.68, top_constraint=R530, worst_forecast=P_E_hat
  20251125: objective_diff=-2,393.82, top_constraint=R131, worst_forecast=P_E_hat
  20251126: objective_diff=-1,166.97, top_constraint=R400, worst_forecast=P_E_hat
  20251127: objective_diff=-2,845.14, top_constraint=R470, worst_forecast=P_E_hat
  20251128: objective_diff=-103.72, top_constraint=R143, worst_forecast=P_E_hat
  20251129: objective_diff=-596.64, top_constraint=R141, worst_forecast=P_E_hat
  20251130: objective_diff=-3,069.90, top_constraint=R141, worst_forecast=P_E_hat

[Optimization Model Attribution Across Periods]

============================================================
Batch Attribution Summary
============================================================

[High-Frequency Sensitive Constraints Across Periods] (30 periods)

[Objective Difference Statistics]
  Mean: -1568.09
  Standard deviation: 2019.13
  Max: +2811.41
  Min: -5730.17

[Batch Forecast Bias Summary]
  P_E_hat: avg_MAE=17.43, avg_RMSE=22.53, avg_MBE=-7.39, normal_ratio=0.23, heavy_tail_ratio=0.93, 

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
    objective_pred: 14117.1
    objective_true: 10536.9
    objective_diff: -3580.17
    objective_diff_pct: -25.36
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R125
    top_sensitivity_score: 0.369
    total_binding_change: 43
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 23.17
    overall_diagnosis: P_E_hat has the largest systematic bias (+4.66) and is the main trigger of constraint sensitivity
    top1_constraint: R125
    top1_sensitivity: 0.368914
    top1_binding_change: -1
    top1_dual_max_change: 2.22861
    top2_constraint: R146
    top2_sensitivity: 0.3664
    top2_binding_change: 1
    top2_dual_max_change: 1.60002
    top3_constraint: R127
    top3_sensitivity: 0.366257
    top3_binding_change: 1
    top3_dual_max_change: 1.56417

  Period: 20251102
    objective_pred: 20205.6
    objective_true: 16948.2
    objective_diff: -3257.45
    objective_diff_pct: -16.12
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R440
    top_sensitivity_score: 0.365
    total_binding_change: 65
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 18.76
    overall_diagnosis: P_E_hat has the largest systematic bias (-3.49) and is the main trigger of constraint sensitivity
    top1_constraint: R440
    top1_sensitivity: 0.364539
    top1_binding_change: -1
    top1_dual_max_change: 1.13485
    top2_constraint: R137
    top2_sensitivity: 0.363391
    top2_binding_change: 1
    top2_dual_max_change: 0.847663
    top3_constraint: R330
    top3_sensitivity: 0.362887
    top3_binding_change: 1
    top3_dual_max_change: 0.721667

  Period: 20251103
    objective_pred: 14376.1
    objective_true: 17187.5
    objective_diff: 2811.41
    objective_diff_pct: 19.56
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R580
    top_sensitivity_score: 0.366
    total_binding_change: 67
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 20.03
    overall_diagnosis: P_E_hat has the largest systematic bias (+1.08) and is the main trigger of constraint sensitivity
    top1_constraint: R580
    top1_sensitivity: 0.366153
    top1_binding_change: 1
    top1_dual_max_change: 1.53833
    top2_constraint: R173
    top2_sensitivity: 0.366153
    top2_binding_change: -1
    top2_dual_max_change: 1.53833
    top3_constraint: R175
    top3_sensitivity: 0.36426
    top3_binding_change: -1
    top3_dual_max_change: 1.06503

  Period: 20251104
    objective_pred: 17035.8
    objective_true: 14994
    objective_diff: -2041.81
    objective_diff_pct: -11.99
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R151
    top_sensitivity_score: 0.364
    total_binding_change: 69
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 21.54
    overall_diagnosis: P_E_hat has the largest systematic bias (-8.74) and is the main trigger of constraint sensitivity
    top1_constraint: R151
    top1_sensitivity: 0.364452
    top1_binding_change: 1
    top1_dual_max_change: 1.11297
    top2_constraint: R149
    top2_sensitivity: 0.362316
    top2_binding_change: 1
    top2_dual_max_change: 0.578926
    top3_constraint: R370
    top3_sensitivity: 0.362223
    top3_binding_change: 1
    top3_dual_max_change: 0.555833

  Period: 20251105
    objective_pred: 19244.5
    objective_true: 13514.3
    objective_diff: -5730.17
    objective_diff_pct: -29.78
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R470
    top_sensitivity_score: 0.361
    total_binding_change: 59
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 21.71
    overall_diagnosis: P_E_hat has the largest systematic bias (+5.34) and is the main trigger of constraint sensitivity
    top1_constraint: R470
    top1_sensitivity: 0.360837
    top1_binding_change: 1
    top1_dual_max_change: 0.209167
    top2_constraint: R248
    top2_sensitivity: 0.36076
    top2_binding_change: 1
    top2_dual_max_change: 0.19
    top3_constraint: R107
    top3_sensitivity: 0.36076
    top3_binding_change: -1
    top3_dual_max_change: 0.19

  Period: 20251106
    objective_pred: 18652.2
    objective_true: 15875.6
    objective_diff: -2776.61
    objective_diff_pct: -14.89
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R260
    top_sensitivity_score: 0.364
    total_binding_change: 55
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 19.79
    overall_diagnosis: P_E_hat has the largest systematic bias (-7.91) and is the main trigger of constraint sensitivity
    top1_constraint: R260
    top1_sensitivity: 0.363852
    top1_binding_change: 1
    top1_dual_max_change: 0.962903
    top2_constraint: R418
    top2_sensitivity: 0.360754
    top2_binding_change: -1
    top2_dual_max_change: 0.18843
    top3_constraint: R489
    top3_sensitivity: 0.360723
    top3_binding_change: 1
    top3_dual_max_change: 0.180833

  Period: 20251107
    objective_pred: 11676.2
    objective_true: 10069.9
    objective_diff: -1606.26
    objective_diff_pct: -13.76
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R255
    top_sensitivity_score: 0.364
    total_binding_change: 61
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 13.83
    overall_diagnosis: P_E_hat has the largest systematic bias (-9.14) and is the main trigger of constraint sensitivity
    top1_constraint: R255
    top1_sensitivity: 0.36354
    top1_binding_change: -1
    top1_dual_max_change: 0.885
    top2_constraint: R302
    top2_sensitivity: 0.360602
    top2_binding_change: 1
    top2_dual_max_change: 0.150398
    top3_constraint: R512
    top3_sensitivity: 0.36057
    top3_binding_change: -1
    top3_dual_max_change: 0.142555

  Period: 20251108
    objective_pred: 16473.2
    objective_true: 16256.8
    objective_diff: -216.34
    objective_diff_pct: -1.31
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R340
    top_sensitivity_score: 0.366
    total_binding_change: 69
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 12.17
    overall_diagnosis: P_E_hat has the largest systematic bias (-5.67) and is the main trigger of constraint sensitivity
    top1_constraint: R340
    top1_sensitivity: 0.366027
    top1_binding_change: 1
    top1_dual_max_change: 1.50667
    top2_constraint: R330
    top2_sensitivity: 0.364847
    top2_binding_change: 1
    top2_dual_max_change: 1.21167
    top3_constraint: R163
    top3_sensitivity: 0.364637
    top3_binding_change: 1
    top3_dual_max_change: 1.15917

  Period: 20251109
    objective_pred: 11686.2
    objective_true: 8014.47
    objective_diff: -3671.69
    objective_diff_pct: -31.42
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R507
    top_sensitivity_score: 0.361
    total_binding_change: 40
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 19.02
    overall_diagnosis: P_E_hat has the largest systematic bias (+2.92) and is the main trigger of constraint sensitivity
    top1_constraint: R507
    top1_sensitivity: 0.360743
    top1_binding_change: -1
    top1_dual_max_change: 0.185833
    top2_constraint: R542
    top2_sensitivity: 0.360637
    top2_binding_change: -1
    top2_dual_max_change: 0.159229
    top3_constraint: R509
    top3_sensitivity: 0.36059
    top3_binding_change: -1
    top3_dual_max_change: 0.1475

  Period: 20251110
    objective_pred: 19633.7
    objective_true: 15013.1
    objective_diff: -4620.58
    objective_diff_pct: -23.53
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R370
    top_sensitivity_score: 0.364
    total_binding_change: 67
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 20.55
    overall_diagnosis: P_E_hat has the largest systematic bias (-9.81) and is the main trigger of constraint sensitivity
    top1_constraint: R370
    top1_sensitivity: 0.363647
    top1_binding_change: 1
    top1_dual_max_change: 0.911667
    top2_constraint: R131
    top2_sensitivity: 0.363647
    top2_binding_change: -1
    top2_dual_max_change: 0.911667
    top3_constraint: R460
    top3_sensitivity: 0.362387
    top3_binding_change: -1
    top3_dual_max_change: 0.596869

  Period: 20251111
    objective_pred: 16582.9
    objective_true: 12800.2
    objective_diff: -3782.7
    objective_diff_pct: -22.81
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R149
    top_sensitivity_score: 0.363
    total_binding_change: 69
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 15.83
    overall_diagnosis: P_E_hat has the largest systematic bias (-9.40) and is the main trigger of constraint sensitivity
    top1_constraint: R149
    top1_sensitivity: 0.363162
    top1_binding_change: 1
    top1_dual_max_change: 0.790558
    top2_constraint: R420
    top2_sensitivity: 0.36224
    top2_binding_change: 1
    top2_dual_max_change: 0.56
    top3_constraint: R460
    top3_sensitivity: 0.361637
    top3_binding_change: -1
    top3_dual_max_change: 0.409167

  Period: 20251112
    objective_pred: 14443.1
    objective_true: 12133
    objective_diff: -2310.01
    objective_diff_pct: -15.99
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R103
    top_sensitivity_score: 0.363
    total_binding_change: 68
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 19.86
    overall_diagnosis: P_E_hat has the largest systematic bias (-13.31) and is the main trigger of constraint sensitivity
    top1_constraint: R103
    top1_sensitivity: 0.36302
    top1_binding_change: -1
    top1_dual_max_change: 0.754931
    top2_constraint: R632
    top2_sensitivity: 0.360593
    top2_binding_change: -1
    top2_dual_max_change: 0.148187
    top3_constraint: R228
    top3_sensitivity: 0.360513
    top3_binding_change: 1
    top3_dual_max_change: 0.128333

  Period: 20251113
    objective_pred: 14121.4
    objective_true: 11693.7
    objective_diff: -2427.72
    objective_diff_pct: -17.19
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R450
    top_sensitivity_score: 0.363
    total_binding_change: 49
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 16.66
    overall_diagnosis: P_E_hat has the largest systematic bias (-13.28) and is the main trigger of constraint sensitivity
    top1_constraint: R450
    top1_sensitivity: 0.36318
    top1_binding_change: -1
    top1_dual_max_change: 0.795066
    top2_constraint: R440
    top2_sensitivity: 0.360982
    top2_binding_change: 1
    top2_dual_max_change: 0.245515
    top3_constraint: R417
    top3_sensitivity: 0.360688
    top3_binding_change: -1
    top3_dual_max_change: 0.171985

  Period: 20251114
    objective_pred: 8468.83
    objective_true: 9166.32
    objective_diff: 697.49
    objective_diff_pct: 8.24
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R420
    top_sensitivity_score: 0.363
    total_binding_change: 55
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 10.45
    overall_diagnosis: P_E_hat has the largest systematic bias (-9.83) and is the main trigger of constraint sensitivity
    top1_constraint: R420
    top1_sensitivity: 0.363243
    top1_binding_change: 1
    top1_dual_max_change: 0.810832
    top2_constraint: R149
    top2_sensitivity: 0.362362
    top2_binding_change: 1
    top2_dual_max_change: 0.590573
    top3_constraint: R450
    top3_sensitivity: 0.361731
    top3_binding_change: -1
    top3_dual_max_change: 0.43272

  Period: 20251115
    objective_pred: 12022.4
    objective_true: 9179.17
    objective_diff: -2843.26
    objective_diff_pct: -23.65
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R340
    top_sensitivity_score: 0.371
    total_binding_change: 58
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 19.49
    overall_diagnosis: P_E_hat has the largest systematic bias (+1.17) and is the main trigger of constraint sensitivity
    top1_constraint: R340
    top1_sensitivity: 0.371453
    top1_binding_change: 1
    top1_dual_max_change: 2.86333
    top2_constraint: R125
    top2_sensitivity: 0.371453
    top2_binding_change: -1
    top2_dual_max_change: 2.86333
    top3_constraint: R420
    top3_sensitivity: 0.36309
    top3_binding_change: -1
    top3_dual_max_change: 0.7725

  Period: 20251116
    objective_pred: 10309.6
    objective_true: 12109.8
    objective_diff: 1800.1
    objective_diff_pct: 17.46
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R470
    top_sensitivity_score: 0.362
    total_binding_change: 41
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 7.76
    overall_diagnosis: P_E_hat has the largest systematic bias (-3.44) and is the main trigger of constraint sensitivity
    top1_constraint: R470
    top1_sensitivity: 0.361623
    top1_binding_change: -1
    top1_dual_max_change: 0.405833
    top2_constraint: R478
    top2_sensitivity: 0.360747
    top2_binding_change: 1
    top2_dual_max_change: 0.186667
    top3_constraint: R477
    top3_sensitivity: 0.360743
    top3_binding_change: 1
    top3_dual_max_change: 0.185833

  Period: 20251117
    objective_pred: 10726.1
    objective_true: 7421.28
    objective_diff: -3304.79
    objective_diff_pct: -30.81
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R145
    top_sensitivity_score: 0.361
    total_binding_change: 76
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 15.73
    overall_diagnosis: P_E_hat has the largest systematic bias (-7.50) and is the main trigger of constraint sensitivity
    top1_constraint: R145
    top1_sensitivity: 0.36141
    top1_binding_change: 1
    top1_dual_max_change: 0.352492
    top2_constraint: R380
    top2_sensitivity: 0.361067
    top2_binding_change: 1
    top2_dual_max_change: 0.266667
    top3_constraint: R133
    top3_sensitivity: 0.361067
    top3_binding_change: -1
    top3_dual_max_change: 0.266667

  Period: 20251118
    objective_pred: 12966.9
    objective_true: 12981.6
    objective_diff: 14.79
    objective_diff_pct: 0.11
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R143
    top_sensitivity_score: 0.363
    total_binding_change: 45
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 18.53
    overall_diagnosis: P_E_hat has the largest systematic bias (-14.35) and is the main trigger of constraint sensitivity
    top1_constraint: R143
    top1_sensitivity: 0.362741
    top1_binding_change: 1
    top1_dual_max_change: 0.685225
    top2_constraint: R460
    top2_sensitivity: 0.361954
    top2_binding_change: 1
    top2_dual_max_change: 0.488409
    top3_constraint: R428
    top3_sensitivity: 0.360763
    top3_binding_change: -1
    top3_dual_max_change: 0.190833

  Period: 20251119
    objective_pred: 13375.5
    objective_true: 14278.4
    objective_diff: 902.88
    objective_diff_pct: 6.75
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R340
    top_sensitivity_score: 0.364
    total_binding_change: 67
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 18.58
    overall_diagnosis: P_E_hat has the largest systematic bias (-14.29) and is the main trigger of constraint sensitivity
    top1_constraint: R340
    top1_sensitivity: 0.36446
    top1_binding_change: 1
    top1_dual_max_change: 1.115
    top2_constraint: R125
    top2_sensitivity: 0.36446
    top2_binding_change: -1
    top2_dual_max_change: 1.115
    top3_constraint: R410
    top3_sensitivity: 0.361969
    top3_binding_change: -1
    top3_dual_max_change: 0.492185

  Period: 20251120
    objective_pred: 67484.5
    objective_true: 67081.5
    objective_diff: -402.98
    objective_diff_pct: -0.6
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R390
    top_sensitivity_score: 0.364
    total_binding_change: 76
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 16.18
    overall_diagnosis: P_E_hat has the largest systematic bias (-5.71) and is the main trigger of constraint sensitivity
    top1_constraint: R390
    top1_sensitivity: 0.363947
    top1_binding_change: 1
    top1_dual_max_change: 0.986667
    top2_constraint: R123
    top2_sensitivity: 0.361666
    top2_binding_change: -1
    top2_dual_max_change: 0.416379
    top3_constraint: R125
    top3_sensitivity: 0.361274
    top3_binding_change: -1
    top3_dual_max_change: 0.31857

  Period: 20251121
    objective_pred: 62512.2
    objective_true: 62996.4
    objective_diff: 484.25
    objective_diff_pct: 0.77
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R330
    top_sensitivity_score: 0.367
    total_binding_change: 75
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 10.73
    overall_diagnosis: P_E_hat has the largest systematic bias (-3.56) and is the main trigger of constraint sensitivity
    top1_constraint: R330
    top1_sensitivity: 0.366937
    top1_binding_change: 1
    top1_dual_max_change: 1.73417
    top2_constraint: R123
    top2_sensitivity: 0.366937
    top2_binding_change: -1
    top2_dual_max_change: 1.73417
    top3_constraint: R400
    top3_sensitivity: 0.363077
    top3_binding_change: 1
    top3_dual_max_change: 0.769167

  Period: 20251122
    objective_pred: 5679.24
    objective_true: 6493.76
    objective_diff: 814.52
    objective_diff_pct: 14.34
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R400
    top_sensitivity_score: 0.362
    total_binding_change: 47
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 17.71
    overall_diagnosis: P_E_hat has the largest systematic bias (-15.73) and is the main trigger of constraint sensitivity
    top1_constraint: R400
    top1_sensitivity: 0.362312
    top1_binding_change: 1
    top1_dual_max_change: 0.578053
    top2_constraint: R450
    top2_sensitivity: 0.360603
    top2_binding_change: -1
    top2_dual_max_change: 0.150762
    top3_constraint: R139
    top3_sensitivity: 0.3602
    top3_binding_change: 1
    top3_dual_max_change: 0.05

  Period: 20251123
    objective_pred: 17202.6
    objective_true: 15367.6
    objective_diff: -1835
    objective_diff_pct: -10.67
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R448
    top_sensitivity_score: 0.365
    total_binding_change: 55
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 21.46
    overall_diagnosis: P_E_hat has the largest systematic bias (-17.77) and is the main trigger of constraint sensitivity
    top1_constraint: R448
    top1_sensitivity: 0.364879
    top1_binding_change: 1
    top1_dual_max_change: 1.21973
    top2_constraint: R540
    top2_sensitivity: 0.36202
    top2_binding_change: 1
    top2_dual_max_change: 0.505
    top3_constraint: R460
    top3_sensitivity: 0.361566
    top3_binding_change: -1
    top3_dual_max_change: 0.39143

  Period: 20251124
    objective_pred: 7395.71
    objective_true: 7411.38
    objective_diff: 15.68
    objective_diff_pct: 0.21
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R530
    top_sensitivity_score: 0.362
    total_binding_change: 58
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 12.7
    overall_diagnosis: P_E_hat has the largest systematic bias (-11.66) and is the main trigger of constraint sensitivity
    top1_constraint: R530
    top1_sensitivity: 0.3622
    top1_binding_change: -1
    top1_dual_max_change: 0.55
    top2_constraint: R480
    top2_sensitivity: 0.360857
    top2_binding_change: 1
    top2_dual_max_change: 0.214167
    top3_constraint: R153
    top3_sensitivity: 0.360857
    top3_binding_change: -1
    top3_dual_max_change: 0.214167

  Period: 20251125
    objective_pred: 168137
    objective_true: 165743
    objective_diff: -2393.82
    objective_diff_pct: -1.42
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R131
    top_sensitivity_score: 0.361
    total_binding_change: 55
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 18.33
    overall_diagnosis: P_E_hat has the largest systematic bias (+9.15) and is the main trigger of constraint sensitivity
    top1_constraint: R131
    top1_sensitivity: 0.36125
    top1_binding_change: -1
    top1_dual_max_change: 0.312378
    top2_constraint: R522
    top2_sensitivity: 0.360606
    top2_binding_change: -1
    top2_dual_max_change: 0.151561
    top3_constraint: R632
    top3_sensitivity: 0.360561
    top3_binding_change: 1
    top3_dual_max_change: 0.140195

  Period: 20251126
    objective_pred: 338549
    objective_true: 337382
    objective_diff: -1166.97
    objective_diff_pct: -0.34
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R400
    top_sensitivity_score: 0.362
    total_binding_change: 50
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 17.48
    overall_diagnosis: P_E_hat has the largest systematic bias (-6.51) and is the main trigger of constraint sensitivity
    top1_constraint: R400
    top1_sensitivity: 0.361557
    top1_binding_change: -1
    top1_dual_max_change: 0.389167
    top2_constraint: R510
    top2_sensitivity: 0.36147
    top2_binding_change: -1
    top2_dual_max_change: 0.3675
    top3_constraint: R139
    top3_sensitivity: 0.361332
    top3_binding_change: 1
    top3_dual_max_change: 0.332952

  Period: 20251127
    objective_pred: 16322
    objective_true: 13476.8
    objective_diff: -2845.14
    objective_diff_pct: -17.43
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R470
    top_sensitivity_score: 0.362
    total_binding_change: 64
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 23.75
    overall_diagnosis: P_E_hat has the largest systematic bias (-9.28) and is the main trigger of constraint sensitivity
    top1_constraint: R470
    top1_sensitivity: 0.362429
    top1_binding_change: 1
    top1_dual_max_change: 0.607334
    top2_constraint: R540
    top2_sensitivity: 0.361492
    top2_binding_change: 1
    top2_dual_max_change: 0.373116
    top3_constraint: R450
    top3_sensitivity: 0.361237
    top3_binding_change: -1
    top3_dual_max_change: 0.309319

  Period: 20251128
    objective_pred: 11377.5
    objective_true: 11273.8
    objective_diff: -103.72
    objective_diff_pct: -0.91
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R143
    top_sensitivity_score: 0.368
    total_binding_change: 72
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 17.64
    overall_diagnosis: P_E_hat has the largest systematic bias (-15.15) and is the main trigger of constraint sensitivity
    top1_constraint: R143
    top1_sensitivity: 0.368003
    top1_binding_change: 1
    top1_dual_max_change: 2.00065
    top2_constraint: R430
    top2_sensitivity: 0.36054
    top2_binding_change: -1
    top2_dual_max_change: 0.135
    top3_constraint: R390
    top3_sensitivity: 0.360467
    top3_binding_change: 1
    top3_dual_max_change: 0.116667

  Period: 20251129
    objective_pred: 9886.81
    objective_true: 9290.17
    objective_diff: -596.64
    objective_diff_pct: -6.03
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R141
    top_sensitivity_score: 0.362
    total_binding_change: 72
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 12.56
    overall_diagnosis: P_E_hat has the largest systematic bias (-9.60) and is the main trigger of constraint sensitivity
    top1_constraint: R141
    top1_sensitivity: 0.362342
    top1_binding_change: 1
    top1_dual_max_change: 0.585603
    top2_constraint: R508
    top2_sensitivity: 0.36166
    top2_binding_change: 1
    top2_dual_max_change: 0.415099
    top3_constraint: R320
    top3_sensitivity: 0.361657
    top3_binding_change: 1
    top3_dual_max_change: 0.414167

  Period: 20251130
    objective_pred: 10349.6
    objective_true: 7279.68
    objective_diff: -3069.9
    objective_diff_pct: -29.66
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R141
    top_sensitivity_score: 0.363
    total_binding_change: 61
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 20.96
    overall_diagnosis: P_E_hat has the largest systematic bias (-20.96) and is the main trigger of constraint sensitivity
    top1_constraint: R141
    top1_sensitivity: 0.362989
    top1_binding_change: -1
    top1_dual_max_change: 0.747129
    top2_constraint: R399
    top2_sensitivity: 0.362061
    top2_binding_change: -1
    top2_dual_max_change: 0.515321
    top3_constraint: R139
    top3_sensitivity: 0.361199
    top3_binding_change: -1
    top3_dual_max_change: 0.299704

[Detailed Attribution Reports for Top 6 Objective-Impact Periods]

------------------------------------------------------------
Detailed Attribution Report for Period 20251105 (|objective_diff|=5,730.17)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 19,244.49
  Actual scenario: 13,514.32
  Difference: -5,730.17 (-29.8%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R470
      Sensitivity score: 0.361 | Priority: LOW
      Dual change: max=0.21, mean=0.21
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [2] R248
      Sensitivity score: 0.361 | Priority: LOW
      Dual change: max=0.19, mean=0.19
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [3] R107
      Sensitivity score: 0.361 | Priority: LOW
      Dual change: max=0.19, mean=0.19
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [4] R552
      Sensitivity score: 0.361 | Priority: LOW
      Dual change: max=0.15, mean=0.15
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [5] R247
      Sensitivity score: 0.361 | Priority: LOW
      Dual change: max=0.15, mean=0.15
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 2.08
    Dominant constraint: R470 (contribution 0.0%)

  P_c:
    Maximum change: 25.05, mean change: 3.38
    Dominant constraint: R470 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 1.90
    Dominant constraint: R470 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.08
    Dominant constraint: R470 (contribution 0.0%)

  E:
    Maximum change: 26.90, mean change: 3.91
    Dominant constraint: R470 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 70 of 70 suggestions

  🟢 [LOW] R470 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R470 moderately to leave buffer against forecast error

  🟢 [LOW] R248 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R248 moderately to leave buffer against forecast error

  🟢 [LOW] R107 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R107 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R552 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R552 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R247 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R247 moderately to leave buffer against forecast error

  🟢 [LOW] R542 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R542 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R249 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R249 moderately to leave buffer against forecast error

  🟢 [LOW] R129 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R129 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R338 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R338 moderately to leave buffer against forecast error

  🟢 [LOW] R125 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R125 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R332 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R332 moderately to leave buffer against forecast error

  🟢 [LOW] R149 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R149 moderately to leave buffer against forecast error

  🟢 [LOW] R339 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R339 moderately to leave buffer against forecast error

  🟢 [LOW] R109 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R109 moderately to leave buffer against forecast error

  🟢 [LOW] R337 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R337 moderately to leave buffer against forecast error

  🟢 [LOW] R359 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R359 moderately to leave buffer against forecast error

  🟢 [LOW] R251 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R251 moderately to leave buffer against forecast error

  🟢 [LOW] R358 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R358 moderately to leave buffer against forecast error

  🟢 [LOW] R167 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R167 moderately to leave buffer against forecast error

  🟢 [LOW] R551 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R551 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R169 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R169 moderately to leave buffer against forecast error

  🟢 [LOW] R561 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R561 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R341 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R341 moderately to leave buffer against forecast error

  🟢 [LOW] R261 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R261 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R361 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R361 moderately to leave buffer against forecast error

  🟢 [LOW] R461 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R461 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R232 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R232 moderately to leave buffer against forecast error

  🟢 [LOW] R51 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R51 moderately to leave buffer against forecast error

  🟢 [LOW] R545 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R545 moderately to leave buffer against forecast error

  🟢 [LOW] R555 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R555 moderately to leave buffer against forecast error

  🟢 [LOW] R593 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R593 moderately to leave buffer against forecast error

  🟢 [LOW] R594 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R594 moderately to leave buffer against forecast error

  🟢 [LOW] R595 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R595 moderately to leave buffer against forecast error

  🟢 [LOW] R596 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R596 moderately to leave buffer against forecast error

  🟢 [LOW] R75 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R75 moderately to leave buffer against forecast error

  🟢 [LOW] R77 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R77 moderately to leave buffer against forecast error

  🟢 [LOW] R79 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R79 moderately to leave buffer against forecast error

  🟢 [LOW] R80 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R80 moderately to leave buffer against forecast error

  🟢 [LOW] R86 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R86 moderately to leave buffer against forecast error

  🟢 [LOW] R235 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R235 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R335 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R335 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R633 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R633 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R634 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R634 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R635 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R635 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R636 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R636 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R74 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R74 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R78 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R78 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R87 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R87 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R88 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R88 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R55 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R55 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R76 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R76 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R347 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R347 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R367 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R367 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R368 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R368 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R371 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R371 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R657 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R657 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R658 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R658 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R659 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R659 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R661 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R661 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R127 (sensitivity=0.300)

  🟢 [LOW] R131 (sensitivity=0.300)

  🟢 [LOW] R357 (sensitivity=0.300)

  🟢 [LOW] R467 (sensitivity=0.300)

  🟢 [LOW] R468 (sensitivity=0.300)

  🟢 [LOW] R469 (sensitivity=0.300)

  🟢 [LOW] R471 (sensitivity=0.300)

  🟢 [LOW] R573 (sensitivity=0.300)

  🟢 [LOW] R574 (sensitivity=0.300)

  🟢 [LOW] R575 (sensitivity=0.300)

  🟢 [LOW] R576 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (+5.34) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20251110 (|objective_diff|=4,620.58)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 19,633.66
  Actual scenario: 15,013.08
  Difference: -4,620.58 (-23.5%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R370
      Sensitivity score: 0.364 | Priority: LOW
      Dual change: max=0.91, mean=0.91
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [2] R131
      Sensitivity score: 0.364 | Priority: LOW
      Dual change: max=0.91, mean=0.91
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [3] R460
      Sensitivity score: 0.362 | Priority: LOW
      Dual change: max=0.60, mean=0.60
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [4] R380
      Sensitivity score: 0.361 | Priority: LOW
      Dual change: max=0.33, mean=0.33
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [5] R488
      Sensitivity score: 0.361 | Priority: LOW
      Dual change: max=0.21, mean=0.21
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 2.09
    Dominant constraint: R370 (contribution 0.0%)

  P_c:
    Maximum change: 40.36, mean change: 5.13
    Dominant constraint: R370 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 1.58
    Dominant constraint: R370 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.10
    Dominant constraint: R370 (contribution 0.0%)

  E:
    Maximum change: 38.65, mean change: 8.68
    Dominant constraint: R370 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 74 of 74 suggestions

  🟢 [LOW] R370 (sensitivity=0.364)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R370 moderately to leave buffer against forecast error

  🟢 [LOW] R131 (sensitivity=0.364)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R131 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R460 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R460 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R380 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R380 moderately to leave buffer against forecast error

  🟢 [LOW] R488 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R488 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R468 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R468 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R378 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R378 moderately to leave buffer against forecast error

  🟢 [LOW] R487 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R487 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R489 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R489 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R368 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R368 moderately to leave buffer against forecast error

  🟢 [LOW] R458 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R458 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R342 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R342 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R358 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R358 moderately to leave buffer against forecast error

  🟢 [LOW] R450 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R450 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R448 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R448 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R399 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R399 moderately to leave buffer against forecast error

  🟢 [LOW] R397 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R397 moderately to leave buffer against forecast error

  🟢 [LOW] R379 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R379 moderately to leave buffer against forecast error

  🟢 [LOW] R419 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R419 moderately to leave buffer against forecast error

  🟢 [LOW] R369 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R369 moderately to leave buffer against forecast error

  🟢 [LOW] R367 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R367 moderately to leave buffer against forecast error

  🟢 [LOW] R109 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R109 moderately to leave buffer against forecast error

  🟢 [LOW] R207 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R207 moderately to leave buffer against forecast error

  🟢 [LOW] R377 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R377 moderately to leave buffer against forecast error

  🟢 [LOW] R99 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R99 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R257 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R257 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R417 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R417 moderately to leave buffer against forecast error

  🟢 [LOW] R209 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R209 moderately to leave buffer against forecast error

  🟢 [LOW] R259 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R259 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R127 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R127 moderately to leave buffer against forecast error

  🟢 [LOW] R351 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R351 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R511 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R511 moderately to leave buffer against forecast error

  🟢 [LOW] R159 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R159 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R135 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R135 moderately to leave buffer against forecast error

  🟢 [LOW] R391 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R391 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R145 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R145 moderately to leave buffer against forecast error

  🟢 [LOW] R371 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R371 moderately to leave buffer against forecast error

  🟢 [LOW] R441 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R441 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R139 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R139 moderately to leave buffer against forecast error

  🟢 [LOW] R411 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R411 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R19 moderately to leave buffer against forecast error

  🟢 [LOW] R211 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R211 moderately to leave buffer against forecast error

  🟢 [LOW] R25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R25 moderately to leave buffer against forecast error

  🟢 [LOW] R345 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R345 moderately to leave buffer against forecast error

  🟢 [LOW] R48 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R48 moderately to leave buffer against forecast error

  🟢 [LOW] R51 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R51 moderately to leave buffer against forecast error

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

  🟢 [LOW] R7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R7 moderately to leave buffer against forecast error

  🟢 [LOW] R76 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R76 moderately to leave buffer against forecast error

  🟢 [LOW] R92 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R92 moderately to leave buffer against forecast error

  🟢 [LOW] R18 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R18 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R24 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R24 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R603 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R603 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R604 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R604 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R605 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R605 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R606 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R606 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R82 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R82 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R93 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R93 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R37 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R37 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R49 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R49 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R261 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R261 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R641 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R641 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R631 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R631 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R381 (sensitivity=0.300)

  🟢 [LOW] R421 (sensitivity=0.300)

  🟢 [LOW] R583 (sensitivity=0.300)

  🟢 [LOW] R584 (sensitivity=0.300)

  🟢 [LOW] R585 (sensitivity=0.300)

  🟢 [LOW] R586 (sensitivity=0.300)

  🟢 [LOW] R78 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-9.81) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20251111 (|objective_diff|=3,782.70)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 16,582.87
  Actual scenario: 12,800.18
  Difference: -3,782.70 (-22.8%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R149
      Sensitivity score: 0.363 | Priority: LOW
      Dual change: max=0.79, mean=0.79
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [2] R420
      Sensitivity score: 0.362 | Priority: LOW
      Dual change: max=0.56, mean=0.56
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [3] R460
      Sensitivity score: 0.362 | Priority: LOW
      Dual change: max=0.41, mean=0.41
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [4] R470
      Sensitivity score: 0.361 | Priority: LOW
      Dual change: max=0.28, mean=0.28
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [5] R133
      Sensitivity score: 0.361 | Priority: LOW
      Dual change: max=0.22, mean=0.22
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 3.48
    Dominant constraint: R708 (contribution 4.4%)

  P_c:
    Maximum change: 50.00, mean change: 4.99
    Dominant constraint: R149 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 1.36
    Dominant constraint: R708 (contribution 4.4%)

  u:
    Maximum change: 1.00, mean change: 0.21
    Dominant constraint: R149 (contribution 0.0%)

  E:
    Maximum change: 44.85, mean change: 6.39
    Dominant constraint: R708 (contribution 4.4%)

[Improvement Suggestions]
  Showing top 84 of 84 suggestions

  🟢 [LOW] R149 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R149 moderately to leave buffer against forecast error

  🟢 [LOW] R420 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R420 moderately to leave buffer against forecast error

  🟢 [LOW] R460 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R460 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R470 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R470 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R133 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R133 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R428 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R428 moderately to leave buffer against forecast error

  🟢 [LOW] R378 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R378 moderately to leave buffer against forecast error

  🟢 [LOW] R408 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R408 moderately to leave buffer against forecast error

  🟢 [LOW] R139 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R139 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R427 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R427 moderately to leave buffer against forecast error

  🟢 [LOW] R438 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R438 moderately to leave buffer against forecast error

  🟢 [LOW] R458 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R458 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R418 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R418 moderately to leave buffer against forecast error

  🟢 [LOW] R417 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R417 moderately to leave buffer against forecast error

  🟢 [LOW] R407 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R407 moderately to leave buffer against forecast error

  🟢 [LOW] R338 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R338 moderately to leave buffer against forecast error

  🟢 [LOW] R409 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R409 moderately to leave buffer against forecast error

  🟢 [LOW] R459 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R459 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R379 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R379 moderately to leave buffer against forecast error

  🟢 [LOW] R457 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R457 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R429 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R429 moderately to leave buffer against forecast error

  🟢 [LOW] R339 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R339 moderately to leave buffer against forecast error

  🟢 [LOW] R437 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R437 moderately to leave buffer against forecast error

  🟢 [LOW] R419 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R419 moderately to leave buffer against forecast error

  🟢 [LOW] R439 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R439 moderately to leave buffer against forecast error

  🟢 [LOW] R509 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R509 moderately to leave buffer against forecast error

  🟢 [LOW] R147 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R147 moderately to leave buffer against forecast error

  🟢 [LOW] R377 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R377 moderately to leave buffer against forecast error

  🟢 [LOW] R155 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R155 moderately to leave buffer against forecast error

  🟢 [LOW] R491 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R491 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R451 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R451 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R337 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R337 moderately to leave buffer against forecast error

  🟢 [LOW] R461 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R461 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R18 moderately to leave buffer against forecast error

  🟢 [LOW] R23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R23 moderately to leave buffer against forecast error

  🟢 [LOW] R241 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R241 moderately to leave buffer against forecast error

  🟢 [LOW] R25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R25 moderately to leave buffer against forecast error

  🟢 [LOW] R50 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R50 moderately to leave buffer against forecast error

  🟢 [LOW] R53 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R53 moderately to leave buffer against forecast error

  🟢 [LOW] R55 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R55 moderately to leave buffer against forecast error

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

  🟢 [LOW] R77 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R77 moderately to leave buffer against forecast error

  🟢 [LOW] R79 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R79 moderately to leave buffer against forecast error

  🟢 [LOW] R84 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R84 moderately to leave buffer against forecast error

  🟢 [LOW] R87 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R87 moderately to leave buffer against forecast error

  🟢 [LOW] R94 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R94 moderately to leave buffer against forecast error

  🟢 [LOW] R19 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R19 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R22 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R22 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R24 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R24 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R603 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R603 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R604 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R604 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R605 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R605 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R606 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R606 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R65 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R65 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R82 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R82 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R85 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R85 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R86 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R86 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R95 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R95 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R45 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R45 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R51 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R51 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R78 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R78 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R347 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R347 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R391 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R391 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R271 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R271 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R671 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R671 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R127 (sensitivity=0.300)

  🟢 [LOW] R135 (sensitivity=0.300)

  🟢 [LOW] R137 (sensitivity=0.300)

  🟢 [LOW] R261 (sensitivity=0.300)

  🟢 [LOW] R341 (sensitivity=0.300)

  🟢 [LOW] R381 (sensitivity=0.300)

  🟢 [LOW] R411 (sensitivity=0.300)

  🟢 [LOW] R421 (sensitivity=0.300)

  🟢 [LOW] R431 (sensitivity=0.300)

  🟢 [LOW] R441 (sensitivity=0.300)

  🟢 [LOW] R508 (sensitivity=0.300)

  🟢 [LOW] R583 (sensitivity=0.300)

  🟢 [LOW] R584 (sensitivity=0.300)

  🟢 [LOW] R585 (sensitivity=0.300)

  🟢 [LOW] R586 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-9.40) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20251109 (|objective_diff|=3,671.69)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 11,686.16
  Actual scenario: 8,014.47
  Difference: -3,671.69 (-31.4%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R507
      Sensitivity score: 0.361 | Priority: LOW
      Dual change: max=0.19, mean=0.19
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [2] R542
      Sensitivity score: 0.361 | Priority: LOW
      Dual change: max=0.16, mean=0.16
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [3] R509
      Sensitivity score: 0.361 | Priority: LOW
      Dual change: max=0.15, mean=0.15
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [4] R342
      Sensitivity score: 0.361 | Priority: LOW
      Dual change: max=0.14, mean=0.14
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [5] R532
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.12, mean=0.12
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

[Decision Change Attribution]

  P_d:
    Maximum change: 36.86, mean change: 2.93
    Dominant constraint: R507 (contribution 0.0%)

  P_c:
    Maximum change: 13.54, mean change: 1.38
    Dominant constraint: R507 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 1.38
    Dominant constraint: R507 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.19
    Dominant constraint: R507 (contribution 0.0%)

  E:
    Maximum change: 19.81, mean change: 3.16
    Dominant constraint: R507 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 48 of 48 suggestions

  🟢 [LOW] R507 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R507 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R542 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R542 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R509 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R509 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R342 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R342 moderately to leave buffer against forecast error

  🟢 [LOW] R532 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R532 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R337 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R337 moderately to leave buffer against forecast error

  🟢 [LOW] R125 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R125 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R165 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R165 moderately to leave buffer against forecast error

  🟢 [LOW] R167 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R167 moderately to leave buffer against forecast error

  🟢 [LOW] R541 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R541 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R551 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R551 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R339 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R339 moderately to leave buffer against forecast error

  🟢 [LOW] R341 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R341 moderately to leave buffer against forecast error

  🟢 [LOW] R501 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R501 moderately to leave buffer against forecast error

  🟢 [LOW] R157 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R157 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R12 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R12 moderately to leave buffer against forecast error

  🟢 [LOW] R16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R16 moderately to leave buffer against forecast error

  🟢 [LOW] R18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R18 moderately to leave buffer against forecast error

  🟢 [LOW] R21 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R21 moderately to leave buffer against forecast error

  🟢 [LOW] R535 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R535 moderately to leave buffer against forecast error

  🟢 [LOW] R545 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R545 moderately to leave buffer against forecast error

  🟢 [LOW] R57 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R57 moderately to leave buffer against forecast error

  🟢 [LOW] R75 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R75 moderately to leave buffer against forecast error

  🟢 [LOW] R77 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R77 moderately to leave buffer against forecast error

  🟢 [LOW] R81 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R81 moderately to leave buffer against forecast error

  🟢 [LOW] R84 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R84 moderately to leave buffer against forecast error

  🟢 [LOW] R90 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R90 moderately to leave buffer against forecast error

  🟢 [LOW] R13 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R13 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R17 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R17 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R19 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R19 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R345 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R345 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R74 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R74 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R76 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R76 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R85 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R85 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R91 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R91 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R80 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R80 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R20 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R20 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R59 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R59 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R661 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R661 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R671 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R671 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R293 (sensitivity=0.300)

  🟢 [LOW] R294 (sensitivity=0.300)

  🟢 [LOW] R295 (sensitivity=0.300)

  🟢 [LOW] R296 (sensitivity=0.300)

  🟢 [LOW] R593 (sensitivity=0.300)

  🟢 [LOW] R594 (sensitivity=0.300)

  🟢 [LOW] R595 (sensitivity=0.300)

  🟢 [LOW] R596 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (+2.92) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20251101 (|objective_diff|=3,580.17)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 14,117.07
  Actual scenario: 10,536.90
  Difference: -3,580.17 (-25.4%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R125
      Sensitivity score: 0.369 | Priority: LOW
      Dual change: max=2.23, mean=2.23
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [2] R146
      Sensitivity score: 0.366 | Priority: LOW
      Dual change: max=1.60, mean=1.60
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [3] R127
      Sensitivity score: 0.366 | Priority: LOW
      Dual change: max=1.56, mean=1.56
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [4] R350
      Sensitivity score: 0.366 | Priority: LOW
      Dual change: max=1.56, mean=1.56
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [5] R529
      Sensitivity score: 0.361 | Priority: LOW
      Dual change: max=0.17, mean=0.17
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

[Decision Change Attribution]

  P_d:
    Maximum change: 15.21, mean change: 0.32
    Dominant constraint: R125 (contribution 0.0%)

  P_c:
    Maximum change: 24.97, mean change: 2.44
    Dominant constraint: R125 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 0.72
    Dominant constraint: R125 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.10
    Dominant constraint: R125 (contribution 0.0%)

  E:
    Maximum change: 11.61, mean change: 1.75
    Dominant constraint: R125 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 45 of 45 suggestions

  🟢 [LOW] R125 (sensitivity=0.369)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R125 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R146 (sensitivity=0.366)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R146 moderately to leave buffer against forecast error

  🟢 [LOW] R127 (sensitivity=0.366)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R127 moderately to leave buffer against forecast error

  🟢 [LOW] R350 (sensitivity=0.366)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R350 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R529 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R529 moderately to leave buffer against forecast error

  🟢 [LOW] R528 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R528 moderately to leave buffer against forecast error

  🟢 [LOW] R527 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R527 moderately to leave buffer against forecast error

  🟢 [LOW] R151 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R151 moderately to leave buffer against forecast error

  🟢 [LOW] R468 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R468 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R141 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R141 moderately to leave buffer against forecast error

  🟢 [LOW] R418 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R418 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R469 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R469 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R338 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R338 moderately to leave buffer against forecast error

  🟢 [LOW] R339 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R339 moderately to leave buffer against forecast error

  🟢 [LOW] R467 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R467 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R417 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R417 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R349 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R349 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R337 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R337 moderately to leave buffer against forecast error

  🟢 [LOW] R348 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R348 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R351 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R351 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R421 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R421 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R471 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R471 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R341 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R341 moderately to leave buffer against forecast error

  🟢 [LOW] R415 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R415 moderately to leave buffer against forecast error

  🟢 [LOW] R42 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R42 moderately to leave buffer against forecast error

  🟢 [LOW] R445 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R445 moderately to leave buffer against forecast error

  🟢 [LOW] R52 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R52 moderately to leave buffer against forecast error

  🟢 [LOW] R81 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R81 moderately to leave buffer against forecast error

  🟢 [LOW] R90 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R90 moderately to leave buffer against forecast error

  🟢 [LOW] R94 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R94 moderately to leave buffer against forecast error

  🟢 [LOW] R412 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R412 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R43 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R43 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R53 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R53 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R80 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R80 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R91 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R91 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R95 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R95 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R41 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R41 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R65 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R65 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R627 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R627 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R631 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R631 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R661 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R661 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R667 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R667 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R671 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R671 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R31 (sensitivity=0.300)

  🟢 [LOW] R531 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (+4.66) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20251117 (|objective_diff|=3,304.79)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 10,726.07
  Actual scenario: 7,421.28
  Difference: -3,304.79 (-30.8%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R145
      Sensitivity score: 0.361 | Priority: LOW
      Dual change: max=0.35, mean=0.35
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [2] R380
      Sensitivity score: 0.361 | Priority: LOW
      Dual change: max=0.27, mean=0.27
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [3] R133
      Sensitivity score: 0.361 | Priority: LOW
      Dual change: max=0.27, mean=0.27
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [4] R143
      Sensitivity score: 0.361 | Priority: LOW
      Dual change: max=0.24, mean=0.24
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [5] R141
      Sensitivity score: 0.361 | Priority: LOW
      Dual change: max=0.23, mean=0.23
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 2.51
    Dominant constraint: R145 (contribution 0.0%)

  P_c:
    Maximum change: 40.36, mean change: 5.68
    Dominant constraint: R145 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 1.93
    Dominant constraint: R145 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.08
    Dominant constraint: R145 (contribution 0.0%)

  E:
    Maximum change: 34.17, mean change: 6.37
    Dominant constraint: R145 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 90 of 90 suggestions

  🟢 [LOW] R145 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R145 moderately to leave buffer against forecast error

  🟢 [LOW] R380 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R380 moderately to leave buffer against forecast error

  🟢 [LOW] R133 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R133 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R143 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R143 moderately to leave buffer against forecast error

  🟢 [LOW] R141 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R141 moderately to leave buffer against forecast error

  🟢 [LOW] R420 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R420 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R131 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R131 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R418 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R418 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R438 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R438 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R498 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R498 moderately to leave buffer against forecast error

  🟢 [LOW] R497 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R497 moderately to leave buffer against forecast error

  🟢 [LOW] R400 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R400 moderately to leave buffer against forecast error

  🟢 [LOW] R488 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R488 moderately to leave buffer against forecast error

  🟢 [LOW] R368 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R368 moderately to leave buffer against forecast error

  🟢 [LOW] R487 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R487 moderately to leave buffer against forecast error

  🟢 [LOW] R378 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R378 moderately to leave buffer against forecast error

  🟢 [LOW] R499 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R499 moderately to leave buffer against forecast error

  🟢 [LOW] R398 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R398 moderately to leave buffer against forecast error

  🟢 [LOW] R489 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R489 moderately to leave buffer against forecast error

  🟢 [LOW] R428 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R428 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R458 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R458 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R417 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R417 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R427 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R427 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R437 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R437 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R123 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R123 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R507 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R507 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R377 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R377 moderately to leave buffer against forecast error

  🟢 [LOW] R262 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R262 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R212 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R212 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R429 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R429 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R419 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R419 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R439 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R439 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R327 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R327 moderately to leave buffer against forecast error

  🟢 [LOW] R329 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R329 moderately to leave buffer against forecast error

  🟢 [LOW] R367 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R367 moderately to leave buffer against forecast error

  🟢 [LOW] R379 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R379 moderately to leave buffer against forecast error

  🟢 [LOW] R457 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R457 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R369 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R369 moderately to leave buffer against forecast error

  🟢 [LOW] R397 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R397 moderately to leave buffer against forecast error

  🟢 [LOW] R402 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R402 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R459 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R459 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R399 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R399 moderately to leave buffer against forecast error

  🟢 [LOW] R501 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R501 moderately to leave buffer against forecast error

  🟢 [LOW] R2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R2 moderately to leave buffer against forecast error

  🟢 [LOW] R215 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R215 moderately to leave buffer against forecast error

  🟢 [LOW] R295 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R295 moderately to leave buffer against forecast error

  🟢 [LOW] R321 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R321 moderately to leave buffer against forecast error

  🟢 [LOW] R405 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R405 moderately to leave buffer against forecast error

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

  🟢 [LOW] R651 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R651 moderately to leave buffer against forecast error

  🟢 [LOW] R76 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R76 moderately to leave buffer against forecast error

  🟢 [LOW] R79 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R79 moderately to leave buffer against forecast error

  🟢 [LOW] R83 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R83 moderately to leave buffer against forecast error

  🟢 [LOW] R292 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R292 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R3 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R3 to prevent forecast error from causing the constraint to be overlooked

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

  🟢 [LOW] R82 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R82 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R75 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R75 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R37 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R37 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R421 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R421 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R431 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R431 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R441 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R441 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R78 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R78 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R341 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R341 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R391 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R391 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R411 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R411 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R641 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R641 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R571 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R571 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R661 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R661 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R671 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R671 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R125 (sensitivity=0.300)

  🟢 [LOW] R127 (sensitivity=0.300)

  🟢 [LOW] R135 (sensitivity=0.300)

  🟢 [LOW] R139 (sensitivity=0.300)

  🟢 [LOW] R331 (sensitivity=0.300)

  🟢 [LOW] R371 (sensitivity=0.300)

  🟢 [LOW] R381 (sensitivity=0.300)

  🟢 [LOW] R401 (sensitivity=0.300)

  🟢 [LOW] R45 (sensitivity=0.300)

  🟢 [LOW] R491 (sensitivity=0.300)

  🟢 [LOW] R583 (sensitivity=0.300)

  🟢 [LOW] R584 (sensitivity=0.300)

  🟢 [LOW] R585 (sensitivity=0.300)

  🟢 [LOW] R586 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-7.50) and is the main trigger of constraint sensitivity

[Top 150 Constraint Attribution Report Across Remaining Periods]
  Aggregated from 24 remaining periods; showing top 150 of 720 constraints by average sensitivity.

  [1] R397
    Average sensitivity: 0.213 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.019, dual_mean=0.019, binding=0.500, slack_max_ratio=7493580.998, slack_mean_ratio=7493580.998
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [2] R81
    Average sensitivity: 0.200 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.542, slack_max_ratio=20827980.685, slack_mean_ratio=20827980.685
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [3] R411
    Average sensitivity: 0.198 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.001, dual_mean=0.001, binding=0.375, slack_max_ratio=401460.430, slack_mean_ratio=401460.430
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [4] R399
    Average sensitivity: 0.198 | Max sensitivity: 0.362 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.039, dual_mean=0.039, binding=0.458, slack_max_ratio=6972747.665, slack_mean_ratio=6972747.665
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [5] R79
    Average sensitivity: 0.186 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=18750000.146, slack_mean_ratio=18750000.146
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [6] R401
    Average sensitivity: 0.184 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.167, slack_max_ratio=1041667.513, slack_mean_ratio=1041667.513
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [7] R74
    Average sensitivity: 0.173 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.458, slack_max_ratio=6185380.879, slack_mean_ratio=6185380.879
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [8] R398
    Average sensitivity: 0.171 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.049, dual_mean=0.049, binding=0.417, slack_max_ratio=7928402.897, slack_mean_ratio=7928402.897
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [9] R4
    Average sensitivity: 0.165 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.458, slack_max_ratio=7493515.207, slack_mean_ratio=7493515.207
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [10] R5
    Average sensitivity: 0.165 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.458, slack_max_ratio=14583333.500, slack_mean_ratio=14583333.500
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [11] R78
    Average sensitivity: 0.165 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.458, slack_max_ratio=4860107.800, slack_mean_ratio=4860107.800
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [12] R563
    Average sensitivity: 0.164 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=4146285.294, slack_mean_ratio=4146285.294
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [13] R564
    Average sensitivity: 0.164 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=4146285.294, slack_mean_ratio=4146285.294
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [14] R565
    Average sensitivity: 0.164 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=4146285.294, slack_mean_ratio=4146285.294
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [15] R566
    Average sensitivity: 0.164 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=4146285.294, slack_mean_ratio=4146285.294
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [16] R381
    Average sensitivity: 0.160 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.001, dual_mean=0.001, binding=0.292, slack_max_ratio=325423.626, slack_mean_ratio=325423.626
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [17] R371
    Average sensitivity: 0.159 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.147, dual_mean=0.147, binding=0.292, slack_max_ratio=3853221.015, slack_mean_ratio=3853221.015
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [18] R73
    Average sensitivity: 0.156 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=4165328.822, slack_mean_ratio=4165328.822
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [19] R541
    Average sensitivity: 0.154 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.005, dual_mean=0.005, binding=0.333, slack_max_ratio=325423.496, slack_mean_ratio=325423.496
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [20] R407
    Average sensitivity: 0.153 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.031, dual_mean=0.031, binding=0.375, slack_max_ratio=3125000.351, slack_mean_ratio=3125000.351
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [21] R139
    Average sensitivity: 0.152 | Max sensitivity: 0.362 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.344, dual_mean=0.344, binding=0.333, slack_max_ratio=12568008.421, slack_mean_ratio=12568008.421
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [22] R83
    Average sensitivity: 0.150 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=10405961.292, slack_mean_ratio=10405961.292
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [23] R75
    Average sensitivity: 0.150 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=4166667.000, slack_mean_ratio=4166667.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [24] R82
    Average sensitivity: 0.150 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=10416666.875, slack_mean_ratio=10416666.875
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [25] R80
    Average sensitivity: 0.150 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=6938808.847, slack_mean_ratio=6938808.847
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [26] R351
    Average sensitivity: 0.148 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.002, dual_mean=0.002, binding=0.375, slack_max_ratio=0.467, slack_mean_ratio=0.467
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [27] R41
    Average sensitivity: 0.147 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=2293778.707, slack_mean_ratio=2293778.707
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [28] R133
    Average sensitivity: 0.145 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.015, dual_mean=0.015, binding=0.333, slack_max_ratio=9440400.055, slack_mean_ratio=9440400.055
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [29] R641
    Average sensitivity: 0.145 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=5353.167, slack_mean_ratio=5353.167
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [30] R43
    Average sensitivity: 0.144 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=8499102.961, slack_mean_ratio=8499102.961
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [31] R437
    Average sensitivity: 0.144 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.016, dual_mean=0.016, binding=0.292, slack_max_ratio=2900686.223, slack_mean_ratio=2900686.223
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [32] R431
    Average sensitivity: 0.140 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.001, dual_mean=0.001, binding=0.292, slack_max_ratio=726882.688, slack_mean_ratio=726882.688
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [33] R709
    Average sensitivity: 0.139 | Max sensitivity: 0.346 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=34.863, dual_mean=34.863, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [34] R389
    Average sensitivity: 0.139 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.204, dual_mean=0.204, binding=0.333, slack_max_ratio=5867706.438, slack_mean_ratio=5867706.438
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [35] R408
    Average sensitivity: 0.138 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.038, dual_mean=0.038, binding=0.333, slack_max_ratio=3125000.310, slack_mean_ratio=3125000.310
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [36] R409
    Average sensitivity: 0.138 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.018, dual_mean=0.018, binding=0.333, slack_max_ratio=3125000.309, slack_mean_ratio=3125000.309
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [37] R51
    Average sensitivity: 0.137 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=4322874.888, slack_mean_ratio=4322874.888
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [38] R341
    Average sensitivity: 0.135 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.042, slack_max_ratio=80.906, slack_mean_ratio=80.906
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [39] R77
    Average sensitivity: 0.135 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=12498661.927, slack_mean_ratio=12498661.927
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [40] R94
    Average sensitivity: 0.135 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=6250000.250, slack_mean_ratio=6250000.250
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [41] R555
    Average sensitivity: 0.135 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=4166666.966, slack_mean_ratio=4166666.966
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [42] R448
    Average sensitivity: 0.134 | Max sensitivity: 0.365 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.076, dual_mean=0.076, binding=0.333, slack_max_ratio=1284806.868, slack_mean_ratio=1284806.868
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [43] R509
    Average sensitivity: 0.134 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.022, dual_mean=0.022, binding=0.333, slack_max_ratio=5772504.377, slack_mean_ratio=5772504.377
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [44] R593
    Average sensitivity: 0.133 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=10416667.034, slack_mean_ratio=10416667.034
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [45] R594
    Average sensitivity: 0.133 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=10416667.034, slack_mean_ratio=10416667.034
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [46] R595
    Average sensitivity: 0.133 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=10416667.034, slack_mean_ratio=10416667.034
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [47] R596
    Average sensitivity: 0.133 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=10416667.034, slack_mean_ratio=10416667.034
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [48] R508
    Average sensitivity: 0.131 | Max sensitivity: 0.362 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.044, dual_mean=0.044, binding=0.292, slack_max_ratio=3775846.469, slack_mean_ratio=3775846.469
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [49] R417
    Average sensitivity: 0.131 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.017, dual_mean=0.017, binding=0.250, slack_max_ratio=4166667.128, slack_mean_ratio=4166667.128
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [50] R439
    Average sensitivity: 0.129 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.010, dual_mean=0.010, binding=0.250, slack_max_ratio=817354.135, slack_mean_ratio=817354.135
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [51] R391
    Average sensitivity: 0.129 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.125, slack_max_ratio=0.661, slack_mean_ratio=0.661
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [52] R419
    Average sensitivity: 0.128 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.031, dual_mean=0.031, binding=0.208, slack_max_ratio=4166666.983, slack_mean_ratio=4166666.983
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [53] R418
    Average sensitivity: 0.128 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.070, dual_mean=0.070, binding=0.250, slack_max_ratio=4166666.989, slack_mean_ratio=4166666.989
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [54] R573
    Average sensitivity: 0.128 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=6935334.784, slack_mean_ratio=6935334.784
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [55] R574
    Average sensitivity: 0.128 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=6935334.784, slack_mean_ratio=6935334.784
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [56] R575
    Average sensitivity: 0.128 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=6935334.784, slack_mean_ratio=6935334.784
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [57] R576
    Average sensitivity: 0.128 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=6935334.784, slack_mean_ratio=6935334.784
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [58] R507
    Average sensitivity: 0.127 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.009, dual_mean=0.009, binding=0.250, slack_max_ratio=3689171.123, slack_mean_ratio=3689171.123
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [59] R137
    Average sensitivity: 0.127 | Max sensitivity: 0.363 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.362, dual_mean=0.362, binding=0.333, slack_max_ratio=6402072.959, slack_mean_ratio=6402072.959
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [60] R20
    Average sensitivity: 0.127 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=3177228.320, slack_mean_ratio=3177228.320
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [61] R18
    Average sensitivity: 0.125 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=6804474.892, slack_mean_ratio=6804474.892
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [62] R53
    Average sensitivity: 0.123 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=4798258.833, slack_mean_ratio=4798258.833
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [63] R387
    Average sensitivity: 0.123 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.013, dual_mean=0.013, binding=0.292, slack_max_ratio=5329638.453, slack_mean_ratio=5329638.453
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [64] R531
    Average sensitivity: 0.122 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.004, dual_mean=0.004, binding=0.292, slack_max_ratio=0.348, slack_mean_ratio=0.348
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [65] R388
    Average sensitivity: 0.121 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.029, dual_mean=0.029, binding=0.292, slack_max_ratio=4101269.100, slack_mean_ratio=4101269.100
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [66] R438
    Average sensitivity: 0.121 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.093, dual_mean=0.093, binding=0.250, slack_max_ratio=2084671.928, slack_mean_ratio=2084671.928
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [67] R331
    Average sensitivity: 0.121 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.686, dual_mean=0.686, binding=0.125, slack_max_ratio=2408823.267, slack_mean_ratio=2408823.267
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [68] R708
    Average sensitivity: 0.120 | Max sensitivity: 0.263 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=30.119, dual_mean=30.119, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [69] R21
    Average sensitivity: 0.120 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=8333333.500, slack_mean_ratio=8333333.500
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [70] R95
    Average sensitivity: 0.120 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=10415328.594, slack_mean_ratio=10415328.594
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [71] R19
    Average sensitivity: 0.120 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=8333333.500, slack_mean_ratio=8333333.500
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [72] R338
    Average sensitivity: 0.120 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.035, dual_mean=0.035, binding=0.250, slack_max_ratio=7302315.674, slack_mean_ratio=7302315.674
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [73] R451
    Average sensitivity: 0.119 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.001, dual_mean=0.001, binding=0.167, slack_max_ratio=1684070.252, slack_mean_ratio=1684070.252
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [74] R710
    Average sensitivity: 0.118 | Max sensitivity: 0.351 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=29.571, dual_mean=29.571, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [75] R461
    Average sensitivity: 0.118 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.015, dual_mean=0.015, binding=0.167, slack_max_ratio=750119.125, slack_mean_ratio=750119.125
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [76] R583
    Average sensitivity: 0.116 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.125, slack_max_ratio=4166667.073, slack_mean_ratio=4166667.073
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [77] R584
    Average sensitivity: 0.116 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.125, slack_max_ratio=4166667.073, slack_mean_ratio=4166667.073
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [78] R585
    Average sensitivity: 0.116 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.125, slack_max_ratio=4166667.073, slack_mean_ratio=4166667.073
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [79] R586
    Average sensitivity: 0.116 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.125, slack_max_ratio=4166667.073, slack_mean_ratio=4166667.073
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [80] R511
    Average sensitivity: 0.116 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.001, dual_mean=0.001, binding=0.125, slack_max_ratio=2083333.652, slack_mean_ratio=2083333.652
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [81] R143
    Average sensitivity: 0.116 | Max sensitivity: 0.368 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.272, dual_mean=0.272, binding=0.250, slack_max_ratio=7348192.287, slack_mean_ratio=7348192.287
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [82] R711
    Average sensitivity: 0.115 | Max sensitivity: 0.351 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=28.680, dual_mean=28.680, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [83] R339
    Average sensitivity: 0.115 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.018, dual_mean=0.018, binding=0.292, slack_max_ratio=8246136.387, slack_mean_ratio=8246136.387
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [84] R421
    Average sensitivity: 0.114 | Max sensitivity: 0.362 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.022, dual_mean=0.022, binding=0.083, slack_max_ratio=4166666.962, slack_mean_ratio=4166666.962
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [85] R92
    Average sensitivity: 0.113 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=11041527.728, slack_mean_ratio=11041527.728
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [86] R127
    Average sensitivity: 0.113 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.072, dual_mean=0.072, binding=0.208, slack_max_ratio=8423985.203, slack_mean_ratio=8423985.203
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [87] R337
    Average sensitivity: 0.112 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.020, dual_mean=0.020, binding=0.250, slack_max_ratio=7779811.381, slack_mean_ratio=7779811.381
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [88] R481
    Average sensitivity: 0.112 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.002, dual_mean=0.002, binding=0.208, slack_max_ratio=2439171.130, slack_mean_ratio=2439171.130
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [89] R361
    Average sensitivity: 0.111 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.001, dual_mean=0.001, binding=0.167, slack_max_ratio=1338.518, slack_mean_ratio=1338.518
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [90] R471
    Average sensitivity: 0.110 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.001, dual_mean=0.001, binding=0.125, slack_max_ratio=0.367, slack_mean_ratio=0.367
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [91] R457
    Average sensitivity: 0.109 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.021, dual_mean=0.021, binding=0.208, slack_max_ratio=0.340, slack_mean_ratio=0.340
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [92] R459
    Average sensitivity: 0.109 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.016, dual_mean=0.016, binding=0.208, slack_max_ratio=0.340, slack_mean_ratio=0.340
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [93] R131
    Average sensitivity: 0.109 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.048, dual_mean=0.048, binding=0.167, slack_max_ratio=1.434, slack_mean_ratio=1.434
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [94] R135
    Average sensitivity: 0.109 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.183, dual_mean=0.183, binding=0.250, slack_max_ratio=4150609.577, slack_mean_ratio=4150609.577
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [95] R447
    Average sensitivity: 0.109 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.014, dual_mean=0.014, binding=0.167, slack_max_ratio=1684070.219, slack_mean_ratio=1684070.219
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [96] R449
    Average sensitivity: 0.109 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.007, dual_mean=0.007, binding=0.167, slack_max_ratio=1684070.219, slack_mean_ratio=1684070.219
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [97] R86
    Average sensitivity: 0.108 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=2762877.743, slack_mean_ratio=2762877.743
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [98] R458
    Average sensitivity: 0.107 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.061, dual_mean=0.061, binding=0.250, slack_max_ratio=1673170.574, slack_mean_ratio=1673170.574
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [99] R49
    Average sensitivity: 0.107 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=1681874.221, slack_mean_ratio=1681874.221
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [100] R469
    Average sensitivity: 0.106 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.021, dual_mean=0.021, binding=0.208, slack_max_ratio=0.338, slack_mean_ratio=0.338
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [101] R501
    Average sensitivity: 0.106 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.001, dual_mean=0.001, binding=0.250, slack_max_ratio=2586675.218, slack_mean_ratio=2586675.218
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [102] R420
    Average sensitivity: 0.106 | Max sensitivity: 0.363 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.193, dual_mean=0.193, binding=0.292, slack_max_ratio=9528025.695, slack_mean_ratio=9528025.695
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [103] R87
    Average sensitivity: 0.105 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=10415328.552, slack_mean_ratio=10415328.552
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [104] R93
    Average sensitivity: 0.105 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=0.292, slack_mean_ratio=0.292
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [105] R661
    Average sensitivity: 0.105 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=0.292, slack_mean_ratio=0.292
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [106] R553
    Average sensitivity: 0.105 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=0.299, slack_mean_ratio=0.299
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [107] R554
    Average sensitivity: 0.105 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=0.299, slack_mean_ratio=0.299
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [108] R556
    Average sensitivity: 0.105 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=0.299, slack_mean_ratio=0.299
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [109] R450
    Average sensitivity: 0.104 | Max sensitivity: 0.363 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.161, dual_mean=0.161, binding=0.250, slack_max_ratio=1684070.203, slack_mean_ratio=1684070.203
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [110] R441
    Average sensitivity: 0.104 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.083, slack_max_ratio=416667.095, slack_mean_ratio=416667.095
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [111] R165
    Average sensitivity: 0.103 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.043, dual_mean=0.043, binding=0.250, slack_max_ratio=10384551.058, slack_mean_ratio=10384551.058
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [112] R157
    Average sensitivity: 0.103 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.015, dual_mean=0.015, binding=0.250, slack_max_ratio=4166666.973, slack_mean_ratio=4166666.973
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [113] R712
    Average sensitivity: 0.100 | Max sensitivity: 0.317 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=25.023, dual_mean=25.023, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [114] R428
    Average sensitivity: 0.098 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.096, dual_mean=0.096, binding=0.208, slack_max_ratio=1041666.910, slack_mean_ratio=1041666.910
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [115] R427
    Average sensitivity: 0.098 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.004, dual_mean=0.004, binding=0.208, slack_max_ratio=1041666.910, slack_mean_ratio=1041666.910
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [116] R467
    Average sensitivity: 0.098 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.029, dual_mean=0.029, binding=0.167, slack_max_ratio=0.317, slack_mean_ratio=0.317
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [117] R357
    Average sensitivity: 0.098 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.010, dual_mean=0.010, binding=0.208, slack_max_ratio=0.308, slack_mean_ratio=0.308
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [118] R491
    Average sensitivity: 0.096 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.083, slack_max_ratio=416667.038, slack_mean_ratio=416667.038
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [119] R400
    Average sensitivity: 0.096 | Max sensitivity: 0.363 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.232, dual_mean=0.232, binding=0.208, slack_max_ratio=5440138.828, slack_mean_ratio=5440138.828
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [120] R55
    Average sensitivity: 0.095 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.167, slack_max_ratio=2710445.211, slack_mean_ratio=2710445.211
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [121] R91
    Average sensitivity: 0.095 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=4166666.849, slack_mean_ratio=4166666.849
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [122] R45
    Average sensitivity: 0.095 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.167, slack_max_ratio=3426688.897, slack_mean_ratio=3426688.897
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [123] R468
    Average sensitivity: 0.094 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.077, dual_mean=0.077, binding=0.208, slack_max_ratio=1818651.390, slack_mean_ratio=1818651.390
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [124] R521
    Average sensitivity: 0.093 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.004, dual_mean=0.004, binding=0.208, slack_max_ratio=0.267, slack_mean_ratio=0.267
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [125] R25
    Average sensitivity: 0.092 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=6250000.133, slack_mean_ratio=6250000.133
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [126] R125
    Average sensitivity: 0.092 | Max sensitivity: 0.371 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.326, dual_mean=0.326, binding=0.167, slack_max_ratio=1.571, slack_mean_ratio=1.571
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [127] R163
    Average sensitivity: 0.092 | Max sensitivity: 0.365 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.377, dual_mean=0.377, binding=0.250, slack_max_ratio=12475912.437, slack_mean_ratio=12475912.437
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [128] R440
    Average sensitivity: 0.091 | Max sensitivity: 0.365 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.138, dual_mean=0.138, binding=0.250, slack_max_ratio=6211050.494, slack_mean_ratio=6211050.494
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [129] R27
    Average sensitivity: 0.090 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=3837229.271, slack_mean_ratio=3837229.271
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [130] R551
    Average sensitivity: 0.090 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.002, dual_mean=0.002, binding=0.208, slack_max_ratio=671186.781, slack_mean_ratio=671186.781
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [131] R327
    Average sensitivity: 0.090 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.014, dual_mean=0.014, binding=0.250, slack_max_ratio=7986111.153, slack_mean_ratio=7986111.153
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [132] R329
    Average sensitivity: 0.090 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.011, dual_mean=0.011, binding=0.250, slack_max_ratio=7986111.153, slack_mean_ratio=7986111.153
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [133] R369
    Average sensitivity: 0.090 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.008, dual_mean=0.008, binding=0.250, slack_max_ratio=6131154.682, slack_mean_ratio=6131154.682
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [134] R8
    Average sensitivity: 0.090 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=5752964.735, slack_mean_ratio=5752964.735
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [135] R9
    Average sensitivity: 0.090 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=6250000.125, slack_mean_ratio=6250000.125
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [136] R72
    Average sensitivity: 0.090 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=3807207.833, slack_mean_ratio=3807207.833
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [137] R90
    Average sensitivity: 0.090 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=6250000.125, slack_mean_ratio=6250000.125
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [138] R410
    Average sensitivity: 0.089 | Max sensitivity: 0.362 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.658, dual_mean=0.658, binding=0.208, slack_max_ratio=2083333.539, slack_mean_ratio=2083333.539
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [139] R460
    Average sensitivity: 0.089 | Max sensitivity: 0.362 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.159, dual_mean=0.159, binding=0.208, slack_max_ratio=1263007.513, slack_mean_ratio=1263007.513
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [140] R123
    Average sensitivity: 0.088 | Max sensitivity: 0.367 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.184, dual_mean=0.184, binding=0.208, slack_max_ratio=436145.683, slack_mean_ratio=436145.683
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [141] R321
    Average sensitivity: 0.088 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.635, dual_mean=0.635, binding=0.167, slack_max_ratio=329437.960, slack_mean_ratio=329437.960
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [142] R367
    Average sensitivity: 0.088 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.005, dual_mean=0.005, binding=0.208, slack_max_ratio=4121609.808, slack_mean_ratio=4121609.808
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [143] R377
    Average sensitivity: 0.088 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.005, dual_mean=0.005, binding=0.208, slack_max_ratio=2886252.354, slack_mean_ratio=2886252.354
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [144] R22
    Average sensitivity: 0.087 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=4983055.755, slack_mean_ratio=4983055.755
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [145] R601
    Average sensitivity: 0.087 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=6719.404, slack_mean_ratio=6719.404
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [146] R631
    Average sensitivity: 0.087 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=8029.438, slack_mean_ratio=8029.438
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [147] R29
    Average sensitivity: 0.087 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.125, slack_max_ratio=131732.430, slack_mean_ratio=131732.430
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [148] R161
    Average sensitivity: 0.087 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=0.463, dual_mean=0.463, binding=0.167, slack_max_ratio=6318008.460, slack_mean_ratio=6318008.460
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [149] R706
    Average sensitivity: 0.085 | Max sensitivity: 0.217 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=21.316, dual_mean=21.316, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

  [150] R707
    Average sensitivity: 0.085 | Max sensitivity: 0.243 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 1,559.78
    Average changes: dual_max=21.191, dual_mean=21.191, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251102', '20251130', '20251127', '20251115', '20251103']

============================================================
