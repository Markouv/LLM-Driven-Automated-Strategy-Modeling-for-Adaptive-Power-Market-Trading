
============================================================
Batch Attribution Analysis Report
============================================================

[Per-Period Objective Summary] (30 periods)
  20250401: objective_diff=-259,873.64, top_constraint=R171, worst_forecast=P_E_hat
  20250402: objective_diff=-279,908.71, top_constraint=R170, worst_forecast=P_E_hat
  20250403: objective_diff=-438,062.74, top_constraint=R168, worst_forecast=P_E_hat
  20250404: objective_diff=-220,415.92, top_constraint=R167, worst_forecast=P_E_hat
  20250405: objective_diff=-91,994.67, top_constraint=R167, worst_forecast=P_E_hat
  20250406: objective_diff=-229,066.21, top_constraint=R167, worst_forecast=P_E_hat
  20250407: objective_diff=-180,237.10, top_constraint=R542, worst_forecast=P_E_hat
  20250408: objective_diff=-378,173.70, top_constraint=R167, worst_forecast=P_E_hat
  20250409: objective_diff=-156,487.66, top_constraint=R542, worst_forecast=P_E_hat
  20250410: objective_diff=-279,222.23, top_constraint=R70, worst_forecast=P_E_hat
  20250411: objective_diff=-427,839.17, top_constraint=R563, worst_forecast=P_E_hat
  20250412: objective_diff=-157,428.42, top_constraint=R166, worst_forecast=P_E_hat
  20250413: objective_diff=-170,238.52, top_constraint=R169, worst_forecast=P_E_hat
  20250414: objective_diff=-462,870.09, top_constraint=R553, worst_forecast=P_E_hat
  20250415: objective_diff=-281,201.91, top_constraint=R169, worst_forecast=P_E_hat
  20250416: objective_diff=-351,055.67, top_constraint=R70, worst_forecast=P_E_hat
  20250417: objective_diff=-207,806.92, top_constraint=R77, worst_forecast=P_E_hat
  20250418: objective_diff=-95,491.33, top_constraint=R167, worst_forecast=P_E_hat
  20250419: objective_diff=-69,184.12, top_constraint=R171, worst_forecast=P_E_hat
  20250420: objective_diff=-205,882.80, top_constraint=R168, worst_forecast=P_E_hat
  20250421: objective_diff=-166,937.18, top_constraint=R168, worst_forecast=P_E_hat
  20250422: objective_diff=-364,913.39, top_constraint=R168, worst_forecast=P_E_hat
  20250423: objective_diff=-89,279.23, top_constraint=R173, worst_forecast=P_E_hat
  20250424: objective_diff=-102,398.41, top_constraint=R77, worst_forecast=P_E_hat
  20250425: objective_diff=-53,009.64, top_constraint=R564, worst_forecast=P_E_hat
  20250426: objective_diff=-71,034.28, top_constraint=R173, worst_forecast=P_E_hat
  20250427: objective_diff=-86,629.38, top_constraint=R168, worst_forecast=P_E_hat
  20250428: objective_diff=-172,915.33, top_constraint=R707, worst_forecast=P_E_hat
  20250429: objective_diff=-88,684.17, top_constraint=R77, worst_forecast=P_E_hat
  20250430: objective_diff=-182,577.36, top_constraint=R173, worst_forecast=P_E_hat

[Optimization Model Attribution Across Periods]

============================================================
Batch Attribution Summary
============================================================

[High-Frequency Sensitive Constraints Across Periods] (30 periods)

  R168:
    Frequency: 11/30 (36.7%)
    Average sensitivity: 0.655
    Average dual change: 134.00
    Cumulative active-set change: 11 intervals

  R170:
    Frequency: 10/30 (33.3%)
    Average sensitivity: 0.654
    Average dual change: 170.35
    Cumulative active-set change: 10 intervals

  R172:
    Frequency: 7/30 (23.3%)
    Average sensitivity: 0.562
    Average dual change: 115.04
    Cumulative active-set change: 7 intervals

  R166:
    Frequency: 7/30 (23.3%)
    Average sensitivity: 0.577
    Average dual change: 56.54
    Cumulative active-set change: 7 intervals

  R169:
    Frequency: 6/30 (20.0%)
    Average sensitivity: 0.698
    Average dual change: 916.91
    Cumulative active-set change: 6 intervals

[Objective Difference Statistics]
  Mean: -210694.00
  Standard deviation: 119234.88
  Max: -53009.64
  Min: -462870.09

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
    objective_pred: 269340
    objective_true: 9466.07
    objective_diff: -259874
    objective_diff_pct: -96.49
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 2
    top_sensitive_constraint: R171
    top_sensitivity_score: 0.76
    total_binding_change: 129
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 239.73
    overall_diagnosis: Highly sensitive constraints: ['R171', 'R172']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-212.71) and is the main trigger of constraint sensitivity
    top1_constraint: R171
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 191.07
    top2_constraint: R172
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 293.933
    top3_constraint: R168
    top3_sensitivity: 0.599289
    top3_binding_change: 1
    top3_dual_max_change: 59.8224

  Period: 20250402
    objective_pred: 297479
    objective_true: 17570.7
    objective_diff: -279909
    objective_diff_pct: -94.09
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 4
    top_sensitive_constraint: R170
    top_sensitivity_score: 0.76
    total_binding_change: 106
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 246.67
    overall_diagnosis: Highly sensitive constraints: ['R170', 'R172']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-218.24) and is the main trigger of constraint sensitivity
    top1_constraint: R170
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 360.411
    top2_constraint: R172
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 186.1
    top3_constraint: R168
    top3_sensitivity: 0.648738
    top3_binding_change: 1
    top3_dual_max_change: 72.1844

  Period: 20250403
    objective_pred: 453672
    objective_true: 15609
    objective_diff: -438063
    objective_diff_pct: -96.56
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 5
    top_sensitive_constraint: R168
    top_sensitivity_score: 0.76
    total_binding_change: 114
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 364.48
    overall_diagnosis: Highly sensitive constraints: ['R168', 'R170', 'R172']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-339.73) and is the main trigger of constraint sensitivity
    top1_constraint: R168
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 573.134
    top2_constraint: R170
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 573.225
    top3_constraint: R172
    top3_sensitivity: 0.76
    top3_binding_change: 1
    top3_dual_max_change: 271.978

  Period: 20250404
    objective_pred: 241894
    objective_true: 21478.1
    objective_diff: -220416
    objective_diff_pct: -91.12
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R167
    top_sensitivity_score: 0.76
    total_binding_change: 79
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 169.88
    overall_diagnosis: Highly sensitive constraints: ['R167', 'R173', 'R556']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+10.24) and is the main trigger of constraint sensitivity
    top1_constraint: R167
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 557.26
    top2_constraint: R173
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 817.058
    top3_constraint: R556
    top3_sensitivity: 0.76
    top3_binding_change: 1
    top3_dual_max_change: 817.114

  Period: 20250405
    objective_pred: 117249
    objective_true: 25254.5
    objective_diff: -91994.7
    objective_diff_pct: -78.46
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: R167
    top_sensitivity_score: 0.76
    total_binding_change: 96
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 102.4
    overall_diagnosis: Highly sensitive constraints: ['R167']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+43.04) and is the main trigger of constraint sensitivity
    top1_constraint: R167
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 502.586
    top2_constraint: R533
    top2_sensitivity: 0.412446
    top2_binding_change: 1
    top2_dual_max_change: 13.1115
    top3_constraint: R572
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 361.445

  Period: 20250406
    objective_pred: 249953
    objective_true: 20886.4
    objective_diff: -229066
    objective_diff_pct: -91.64
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: R167
    top_sensitivity_score: 0.76
    total_binding_change: 86
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 310.96
    overall_diagnosis: Highly sensitive constraints: ['R167']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+270.93) and is the main trigger of constraint sensitivity
    top1_constraint: R167
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 276.237
    top2_constraint: R545
    top2_sensitivity: 0.403822
    top2_binding_change: 1
    top2_dual_max_change: 10.9556
    top3_constraint: R562
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 950.881

  Period: 20250407
    objective_pred: 305042
    objective_true: 124805
    objective_diff: -180237
    objective_diff_pct: -59.09
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R542
    top_sensitivity_score: 0.76
    total_binding_change: 82
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 452.31
    overall_diagnosis: Highly sensitive constraints: ['R542']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+345.21) and is the main trigger of constraint sensitivity
    top1_constraint: R542
    top1_sensitivity: 0.76
    top1_binding_change: -1
    top1_dual_max_change: 1658.91
    top2_constraint: R562
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 378.191
    top3_constraint: R707
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 5454.81

  Period: 20250408
    objective_pred: 402227
    objective_true: 24053.2
    objective_diff: -378174
    objective_diff_pct: -94.02
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 2
    top_sensitive_constraint: R167
    top_sensitivity_score: 0.76
    total_binding_change: 58
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 435.42
    overall_diagnosis: Highly sensitive constraints: ['R167']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+364.88) and is the main trigger of constraint sensitivity
    top1_constraint: R167
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 540.652
    top2_constraint: R544
    top2_sensitivity: 0.59546
    top2_binding_change: -1
    top2_dual_max_change: 58.8651
    top3_constraint: R533
    top3_sensitivity: 0.4669
    top3_binding_change: 1
    top3_dual_max_change: 26.7249

  Period: 20250409
    objective_pred: 367228
    objective_true: 210740
    objective_diff: -156488
    objective_diff_pct: -42.61
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R542
    top_sensitivity_score: 0.4
    total_binding_change: 88
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 484.03
    overall_diagnosis: P_E_hat has the largest systematic bias (+362.28) and is the main trigger of constraint sensitivity
    top1_constraint: R542
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 1552.96
    top2_constraint: R552
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 487.32
    top3_constraint: R707
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 1019

  Period: 20250410
    objective_pred: 311175
    objective_true: 31953.1
    objective_diff: -279222
    objective_diff_pct: -89.73
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R70
    top_sensitivity_score: 0.76
    total_binding_change: 69
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 531.16
    overall_diagnosis: Highly sensitive constraints: ['R70']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+528.37) and is the main trigger of constraint sensitivity
    top1_constraint: R70
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 1305.08
    top2_constraint: R554
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 124.037
    top3_constraint: R707
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 486.39

  Period: 20250411
    objective_pred: 444927
    objective_true: 17087.7
    objective_diff: -427839
    objective_diff_pct: -96.16
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 2
    top_sensitive_constraint: R563
    top_sensitivity_score: 0.76
    total_binding_change: 53
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 676.15
    overall_diagnosis: Highly sensitive constraints: ['R563']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+674.92) and is the main trigger of constraint sensitivity
    top1_constraint: R563
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 704.959
    top2_constraint: R77
    top2_sensitivity: 0.621446
    top2_binding_change: 1
    top2_dual_max_change: 65.3615
    top3_constraint: R543
    top3_sensitivity: 0.407892
    top3_binding_change: -1
    top3_dual_max_change: 11.9729

  Period: 20250412
    objective_pred: 176944
    objective_true: 19515.3
    objective_diff: -157428
    objective_diff_pct: -88.97
    n_high_sensitivity_constraints: 4
    n_medium_sensitivity_constraints: 2
    top_sensitive_constraint: R166
    top_sensitivity_score: 0.76
    total_binding_change: 106
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 149.9
    overall_diagnosis: Highly sensitive constraints: ['R166', 'R168', 'R169']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-114.52) and is the main trigger of constraint sensitivity
    top1_constraint: R166
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 116.234
    top2_constraint: R168
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 146.236
    top3_constraint: R169
    top3_sensitivity: 0.76
    top3_binding_change: 1
    top3_dual_max_change: 402.762

  Period: 20250413
    objective_pred: 186688
    objective_true: 16449.8
    objective_diff: -170239
    objective_diff_pct: -91.19
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 8
    top_sensitive_constraint: R169
    top_sensitivity_score: 0.76
    total_binding_change: 126
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 138.44
    overall_diagnosis: Highly sensitive constraints: ['R169']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-99.23) and is the main trigger of constraint sensitivity
    top1_constraint: R169
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 1014.19
    top2_constraint: R166
    top2_sensitivity: 0.67396
    top2_binding_change: 1
    top2_dual_max_change: 78.4899
    top3_constraint: R170
    top3_sensitivity: 0.548254
    top3_binding_change: 1
    top3_dual_max_change: 47.0635

  Period: 20250414
    objective_pred: 475254
    objective_true: 12384
    objective_diff: -462870
    objective_diff_pct: -97.39
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: R553
    top_sensitivity_score: 0.76
    total_binding_change: 74
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 679.28
    overall_diagnosis: Highly sensitive constraints: ['R553', 'R77']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+676.47) and is the main trigger of constraint sensitivity
    top1_constraint: R553
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 1099.69
    top2_constraint: R77
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 614.329
    top3_constraint: R542
    top3_sensitivity: 0.525506
    top3_binding_change: -1
    top3_dual_max_change: 41.3764

  Period: 20250415
    objective_pred: 294062
    objective_true: 12860.1
    objective_diff: -281202
    objective_diff_pct: -95.63
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 5
    top_sensitive_constraint: R169
    top_sensitivity_score: 0.76
    total_binding_change: 96
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 204.39
    overall_diagnosis: Highly sensitive constraints: ['R169', 'R564']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+0.70) and is the main trigger of constraint sensitivity
    top1_constraint: R169
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 1220.02
    top2_constraint: R564
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 2024.23
    top3_constraint: R166
    top3_sensitivity: 0.677604
    top3_binding_change: 1
    top3_dual_max_change: 79.4009

  Period: 20250416
    objective_pred: 364028
    objective_true: 12972.7
    objective_diff: -351056
    objective_diff_pct: -96.44
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R70
    top_sensitivity_score: 0.76
    total_binding_change: 64
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 532.58
    overall_diagnosis: Highly sensitive constraints: ['R70', 'R77']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+525.11) and is the main trigger of constraint sensitivity
    top1_constraint: R70
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 144.059
    top2_constraint: R77
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 388.67
    top3_constraint: R552
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 736.437

  Period: 20250417
    objective_pred: 222520
    objective_true: 14713.1
    objective_diff: -207807
    objective_diff_pct: -93.39
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R77
    top_sensitivity_score: 0.76
    total_binding_change: 73
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 318.66
    overall_diagnosis: Highly sensitive constraints: ['R77']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+308.33) and is the main trigger of constraint sensitivity
    top1_constraint: R77
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 455.835
    top2_constraint: R707
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 261.826
    top3_constraint: R708
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 4560.1

  Period: 20250418
    objective_pred: 113822
    objective_true: 18330.8
    objective_diff: -95491.3
    objective_diff_pct: -83.9
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 3
    top_sensitive_constraint: R167
    top_sensitivity_score: 0.76
    total_binding_change: 97
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 128.8
    overall_diagnosis: Highly sensitive constraints: ['R167']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+77.79) and is the main trigger of constraint sensitivity
    top1_constraint: R167
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 347.203
    top2_constraint: R534
    top2_sensitivity: 0.492485
    top2_binding_change: 1
    top2_dual_max_change: 33.1212
    top3_constraint: R542
    top3_sensitivity: 0.435772
    top3_binding_change: -1
    top3_dual_max_change: 18.943

  Period: 20250419
    objective_pred: 82194.5
    objective_true: 13010.3
    objective_diff: -69184.1
    objective_diff_pct: -84.17
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 4
    top_sensitive_constraint: R171
    top_sensitivity_score: 0.76
    total_binding_change: 93
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 74.26
    overall_diagnosis: Highly sensitive constraints: ['R171']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-46.37) and is the main trigger of constraint sensitivity
    top1_constraint: R171
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 219.472
    top2_constraint: R170
    top2_sensitivity: 0.589798
    top2_binding_change: 1
    top2_dual_max_change: 57.4494
    top3_constraint: R168
    top3_sensitivity: 0.588538
    top3_binding_change: 1
    top3_dual_max_change: 57.1344

  Period: 20250420
    objective_pred: 216249
    objective_true: 10366.6
    objective_diff: -205883
    objective_diff_pct: -95.21
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: R168
    top_sensitivity_score: 0.76
    total_binding_change: 108
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 184.17
    overall_diagnosis: Highly sensitive constraints: ['R168', 'R170']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-159.70) and is the main trigger of constraint sensitivity
    top1_constraint: R168
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 203.475
    top2_constraint: R170
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 250.554
    top3_constraint: R173
    top3_sensitivity: 0.505034
    top3_binding_change: 1
    top3_dual_max_change: 36.2584

  Period: 20250421
    objective_pred: 177003
    objective_true: 10066.2
    objective_diff: -166937
    objective_diff_pct: -94.31
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R168
    top_sensitivity_score: 0.76
    total_binding_change: 120
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 137.04
    overall_diagnosis: Highly sensitive constraints: ['R168', 'R170', 'R171']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-86.89) and is the main trigger of constraint sensitivity
    top1_constraint: R168
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 122.142
    top2_constraint: R170
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 122.159
    top3_constraint: R171
    top3_sensitivity: 0.76
    top3_binding_change: 1
    top3_dual_max_change: 566.275

  Period: 20250422
    objective_pred: 376005
    objective_true: 11091.7
    objective_diff: -364913
    objective_diff_pct: -97.05
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 4
    top_sensitive_constraint: R168
    top_sensitivity_score: 0.76
    total_binding_change: 99
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 224.69
    overall_diagnosis: Highly sensitive constraints: ['R168', 'R169', 'R170']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-191.15) and is the main trigger of constraint sensitivity
    top1_constraint: R168
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 116.671
    top2_constraint: R169
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 2757.01
    top3_constraint: R170
    top3_sensitivity: 0.76
    top3_binding_change: 1
    top3_dual_max_change: 116.489

  Period: 20250423
    objective_pred: 98473.6
    objective_true: 9194.42
    objective_diff: -89279.2
    objective_diff_pct: -90.66
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: R173
    top_sensitivity_score: 0.695
    total_binding_change: 72
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 108.12
    overall_diagnosis: P_E_hat has the largest systematic bias (+88.45) and is the main trigger of constraint sensitivity
    top1_constraint: R173
    top1_sensitivity: 0.695367
    top1_binding_change: 1
    top1_dual_max_change: 83.8416
    top2_constraint: R552
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 458.653
    top3_constraint: R707
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 505.025

  Period: 20250424
    objective_pred: 110428
    objective_true: 8029.45
    objective_diff: -102398
    objective_diff_pct: -92.73
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R77
    top_sensitivity_score: 0.76
    total_binding_change: 64
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 172.96
    overall_diagnosis: Highly sensitive constraints: ['R77']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+168.15) and is the main trigger of constraint sensitivity
    top1_constraint: R77
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 164.586
    top2_constraint: R552
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 207.106
    top3_constraint: R707
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 2057.41

  Period: 20250425
    objective_pred: 59635.1
    objective_true: 6625.42
    objective_diff: -53009.6
    objective_diff_pct: -88.89
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R564
    top_sensitivity_score: 0.76
    total_binding_change: 73
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 79.24
    overall_diagnosis: Highly sensitive constraints: ['R564']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+71.30) and is the main trigger of constraint sensitivity
    top1_constraint: R564
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 484.437
    top2_constraint: R707
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 357.178
    top3_constraint: R708
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 646.99

  Period: 20250426
    objective_pred: 76301.4
    objective_true: 5267.16
    objective_diff: -71034.3
    objective_diff_pct: -93.1
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 7
    top_sensitive_constraint: R173
    top_sensitivity_score: 0.76
    total_binding_change: 73
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 66.09
    overall_diagnosis: Highly sensitive constraints: ['R173']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-15.75) and is the main trigger of constraint sensitivity
    top1_constraint: R173
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 120.852
    top2_constraint: R565
    top2_sensitivity: 0.5506
    top2_binding_change: 1
    top2_dual_max_change: 47.65
    top3_constraint: R576
    top3_sensitivity: 0.550123
    top3_binding_change: 1
    top3_dual_max_change: 47.5308

  Period: 20250427
    objective_pred: 93519.4
    objective_true: 6889.98
    objective_diff: -86629.4
    objective_diff_pct: -92.63
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 5
    top_sensitive_constraint: R168
    top_sensitivity_score: 0.726
    total_binding_change: 87
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 90.58
    overall_diagnosis: Highly sensitive constraints: ['R168']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-68.75) and is the main trigger of constraint sensitivity
    top1_constraint: R168
    top1_sensitivity: 0.725614
    top1_binding_change: 1
    top1_dual_max_change: 91.4034
    top2_constraint: R576
    top2_sensitivity: 0.652278
    top2_binding_change: 1
    top2_dual_max_change: 73.0696
    top3_constraint: R575
    top3_sensitivity: 0.651395
    top3_binding_change: 1
    top3_dual_max_change: 72.8487

  Period: 20250428
    objective_pred: 180459
    objective_true: 7543.77
    objective_diff: -172915
    objective_diff_pct: -95.82
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R707
    top_sensitivity_score: 0.4
    total_binding_change: 57
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 297.29
    overall_diagnosis: P_E_hat has the largest systematic bias (+295.55) and is the main trigger of constraint sensitivity
    top1_constraint: R707
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 1316.27
    top2_constraint: R708
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 3765.37
    top3_constraint: R709
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 3765.37

  Period: 20250429
    objective_pred: 97093.2
    objective_true: 8409.06
    objective_diff: -88684.2
    objective_diff_pct: -91.34
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: R77
    top_sensitivity_score: 0.463
    total_binding_change: 67
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 164.01
    overall_diagnosis: P_E_hat has the largest systematic bias (+161.16) and is the main trigger of constraint sensitivity
    top1_constraint: R77
    top1_sensitivity: 0.463303
    top1_binding_change: 1
    top1_dual_max_change: 25.8258
    top2_constraint: R552
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 140.426
    top3_constraint: R707
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 808.738

  Period: 20250430
    objective_pred: 190505
    objective_true: 7927.81
    objective_diff: -182577
    objective_diff_pct: -95.84
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: R173
    top_sensitivity_score: 0.76
    total_binding_change: 94
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 160.69
    overall_diagnosis: Highly sensitive constraints: ['R173']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+67.05) and is the main trigger of constraint sensitivity
    top1_constraint: R173
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 732.84
    top2_constraint: R167
    top2_sensitivity: 0.605822
    top2_binding_change: 1
    top2_dual_max_change: 61.4554
    top3_constraint: R562
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 285.063

[Detailed Attribution Reports for Top 6 Objective-Impact Periods]

------------------------------------------------------------
Detailed Attribution Report for Period 20250414 (|objective_diff|=462,870.09)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 475,254.04
  Actual scenario: 12,383.96
  Difference: -462,870.09 (-97.4%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R553
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=1099.69, mean=1099.69
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: Maximum dual change is 1099.7, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [2] R77
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=614.33, mean=614.33
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: Maximum dual change is 614.3, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [3] R542
      Sensitivity score: 0.526 | Priority: MEDIUM
      Dual change: max=41.38, mean=41.38
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [4] R707
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=9132.27, mean=9132.27
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 9132.3, indicating that forecast error materially changed the marginal value of this constraint

  [5] R708
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=9132.27, mean=9132.27
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 9132.3, indicating that forecast error materially changed the marginal value of this constraint

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 2.23
    Dominant constraint: R710 (contribution 21.3%)

  P_c:
    Maximum change: 50.64, mean change: 4.01
    Dominant constraint: R553 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 2.16
    Dominant constraint: R710 (contribution 21.3%)

  u:
    Maximum change: 1.00, mean change: 0.19
    Dominant constraint: R710 (contribution 21.3%)

  E:
    Maximum change: 28.73, mean change: 5.12
    Dominant constraint: R710 (contribution 21.3%)

[Improvement Suggestions]
  Showing top 86 of 86 suggestions

  🔴 [HIGH] R553 (sensitivity=0.760)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 1099.7, mean dual change is 1099.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of R553 moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to R553 in the objective to reduce sensitivity to forecast error

  🔴 [HIGH] R77 (sensitivity=0.760)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 614.3, mean dual change is 614.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of R77 moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to R77 in the objective to reduce sensitivity to forecast error

  🟡 [MEDIUM] R542 (sensitivity=0.526)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R542 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R707 (sensitivity=0.400)
    Evidence: Maximum dual change is 9132.3, mean dual change is 9132.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R707 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R708 (sensitivity=0.400)
    Evidence: Maximum dual change is 9132.3, mean dual change is 9132.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R708 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R709 (sensitivity=0.400)
    Evidence: Maximum dual change is 9132.3, mean dual change is 9132.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R709 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R71 (sensitivity=0.400)
    Evidence: Maximum dual change is 3397.0, mean dual change is 3397.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R71 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R710 (sensitivity=0.400)
    Evidence: Maximum dual change is 9132.6, mean dual change is 9132.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R710 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R711 (sensitivity=0.400)
    Evidence: Maximum dual change is 464.0, mean dual change is 464.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R711 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R712 (sensitivity=0.400)
    Evidence: Maximum dual change is 103.9, mean dual change is 103.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R712 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R370 (sensitivity=0.380)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R370 moderately to leave buffer against forecast error

  🟢 [LOW] R131 (sensitivity=0.380)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R131 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R562 (sensitivity=0.368)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R562 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R375 (sensitivity=0.366)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R375 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R139 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R139 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R395 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R395 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R408 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R408 moderately to leave buffer against forecast error

  🟢 [LOW] R445 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R445 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R425 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R425 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R161 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R161 moderately to leave buffer against forecast error

  🟢 [LOW] R518 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R518 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R385 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R385 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R405 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R405 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R419 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R419 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R407 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R407 moderately to leave buffer against forecast error

  🟢 [LOW] R458 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R458 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R519 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R519 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R368 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R368 moderately to leave buffer against forecast error

  🟢 [LOW] R505 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R505 moderately to leave buffer against forecast error

  🟢 [LOW] R409 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R409 moderately to leave buffer against forecast error

  🟢 [LOW] R517 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R517 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R367 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R367 moderately to leave buffer against forecast error

  🟢 [LOW] R430 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R430 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R572 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R572 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R428 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R428 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R369 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R369 moderately to leave buffer against forecast error

  🟢 [LOW] R134 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R134 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R421 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R421 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R411 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R411 moderately to leave buffer against forecast error

  🟢 [LOW] R521 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R521 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R371 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R371 moderately to leave buffer against forecast error

  🟢 [LOW] R501 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R501 moderately to leave buffer against forecast error

  🟢 [LOW] R157 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R157 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R130 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R130 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R128 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R128 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R1 moderately to leave buffer against forecast error

  🟢 [LOW] R158 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R158 moderately to leave buffer against forecast error

  🟢 [LOW] R22 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R22 moderately to leave buffer against forecast error

  🟢 [LOW] R4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R4 moderately to leave buffer against forecast error

  🟢 [LOW] R423 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R423 moderately to leave buffer against forecast error

  🟢 [LOW] R554 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R554 moderately to leave buffer against forecast error

  🟢 [LOW] R555 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R555 moderately to leave buffer against forecast error

  🟢 [LOW] R556 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R556 moderately to leave buffer against forecast error

  🟢 [LOW] R56 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R56 moderately to leave buffer against forecast error

  🟢 [LOW] R58 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R58 moderately to leave buffer against forecast error

  🟢 [LOW] R581 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R581 moderately to leave buffer against forecast error

  🟢 [LOW] R6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R6 moderately to leave buffer against forecast error

  🟢 [LOW] R641 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R641 moderately to leave buffer against forecast error

  🟢 [LOW] R91 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R91 moderately to leave buffer against forecast error

  🟢 [LOW] R93 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R93 moderately to leave buffer against forecast error

  🟢 [LOW] R23 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R23 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R5 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R5 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R57 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R57 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R59 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R59 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R7 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R7 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R76 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R76 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R90 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R90 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R92 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R92 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R0 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R0 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R132 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R132 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R136 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R136 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R138 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R138 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R146 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R146 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R353 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R353 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R363 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R363 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R543 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R543 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R544 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R544 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R545 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R545 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R546 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R546 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R611 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R611 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R621 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R621 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R563 (sensitivity=0.300)

  🟢 [LOW] R564 (sensitivity=0.300)

  🟢 [LOW] R565 (sensitivity=0.300)

  🟢 [LOW] R566 (sensitivity=0.300)

  🟢 [LOW] R601 (sensitivity=0.300)

[Overall Diagnosis]
  Highly sensitive constraints: ['R553', 'R77']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+676.47) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250403 (|objective_diff|=438,062.74)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 453,671.77
  Actual scenario: 15,609.02
  Difference: -438,062.74 (-96.6%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R168
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=573.13, mean=573.13
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: Maximum dual change is 573.1, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [2] R170
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=573.22, mean=573.22
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: Maximum dual change is 573.2, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [3] R172
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=271.98, mean=271.98
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: Maximum dual change is 272.0, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [4] R171
      Sensitivity score: 0.614 | Priority: MEDIUM
      Dual change: max=63.42, mean=63.42
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: Maximum dual change is 63.4, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [5] R545
      Sensitivity score: 0.589 | Priority: MEDIUM
      Dual change: max=57.23, mean=57.23
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: Maximum dual change is 57.2, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 5.41
    Dominant constraint: R168 (contribution 0.0%)

  P_c:
    Maximum change: 100.00, mean change: 9.72
    Dominant constraint: R168 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 3.85
    Dominant constraint: R168 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.29
    Dominant constraint: R168 (contribution 0.0%)

  E:
    Maximum change: 45.00, mean change: 9.19
    Dominant constraint: R168 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 133 of 133 suggestions

  🔴 [HIGH] R168 (sensitivity=0.760)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 573.1, mean dual change is 573.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of R168 moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to R168 in the objective to reduce sensitivity to forecast error

  🔴 [HIGH] R170 (sensitivity=0.760)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 573.2, mean dual change is 573.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of R170 moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to R170 in the objective to reduce sensitivity to forecast error

  🔴 [HIGH] R172 (sensitivity=0.760)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 272.0, mean dual change is 272.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of R172 moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to R172 in the objective to reduce sensitivity to forecast error

  🟡 [MEDIUM] R171 (sensitivity=0.614)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 63.4, mean dual change is 63.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of R171 moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to R171 in the objective to reduce sensitivity to forecast error

  🟡 [MEDIUM] R545 (sensitivity=0.589)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 57.2, mean dual change is 57.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of R545 moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to R545 in the objective to reduce sensitivity to forecast error

  🟡 [MEDIUM] R546 (sensitivity=0.549)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R546 moderately to leave buffer against forecast error

  🟡 [MEDIUM] R552 (sensitivity=0.472)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R552 to prevent forecast error from causing the constraint to be overlooked

  🟡 [MEDIUM] R166 (sensitivity=0.407)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R166 moderately to leave buffer against forecast error

  🟢 [LOW] R707 (sensitivity=0.400)
    Evidence: Maximum dual change is 833.7, mean dual change is 833.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R707 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R708 (sensitivity=0.400)
    Evidence: Maximum dual change is 6569.5, mean dual change is 6569.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R708 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R709 (sensitivity=0.400)
    Evidence: Maximum dual change is 6569.5, mean dual change is 6569.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R709 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R710 (sensitivity=0.400)
    Evidence: Maximum dual change is 3208.1, mean dual change is 3208.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R710 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R535 (sensitivity=0.389)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R535 moderately to leave buffer against forecast error

  🟢 [LOW] R575 (sensitivity=0.373)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R575 moderately to leave buffer against forecast error

  🟢 [LOW] R435 (sensitivity=0.373)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R435 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R425 (sensitivity=0.372)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R425 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R395 (sensitivity=0.372)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R395 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R565 (sensitivity=0.371)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R565 moderately to leave buffer against forecast error

  🟢 [LOW] R405 (sensitivity=0.371)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R405 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R455 (sensitivity=0.371)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R455 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R570 (sensitivity=0.369)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R570 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R568 (sensitivity=0.365)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R568 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R169 (sensitivity=0.364)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R169 moderately to leave buffer against forecast error

  🟢 [LOW] R558 (sensitivity=0.364)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R558 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R111 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R111 moderately to leave buffer against forecast error

  🟢 [LOW] R420 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R420 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R438 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R438 moderately to leave buffer against forecast error

  🟢 [LOW] R145 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R145 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R440 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R440 moderately to leave buffer against forecast error

  🟢 [LOW] R418 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R418 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R505 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R505 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R147 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R147 moderately to leave buffer against forecast error

  🟢 [LOW] R447 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R447 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R567 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R567 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R557 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R557 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R437 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R437 moderately to leave buffer against forecast error

  🟢 [LOW] R268 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R268 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R439 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R439 moderately to leave buffer against forecast error

  🟢 [LOW] R569 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R569 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R267 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R267 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R559 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R559 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R449 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R449 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R706 (sensitivity=0.361)
    Evidence: Maximum dual change is 90.2, mean dual change is 90.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R706 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R562 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R562 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R572 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R572 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R417 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R417 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R269 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R269 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R542 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R542 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R159 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R159 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R113 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R113 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R144 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R144 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R174 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R174 moderately to leave buffer against forecast error

  🟢 [LOW] R459 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R459 moderately to leave buffer against forecast error

  🟢 [LOW] R115 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R115 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R422 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R422 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R441 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R441 moderately to leave buffer against forecast error

  🟢 [LOW] R451 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R451 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R136 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R136 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R138 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R138 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R401 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R401 moderately to leave buffer against forecast error

  🟢 [LOW] R137 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R137 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R271 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R271 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R281 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R281 moderately to leave buffer against forecast error

  🟢 [LOW] R25 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R25 moderately to leave buffer against forecast error

  🟢 [LOW] R31 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R31 moderately to leave buffer against forecast error

  🟢 [LOW] R351 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R351 moderately to leave buffer against forecast error

  🟢 [LOW] R511 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R511 moderately to leave buffer against forecast error

  🟢 [LOW] R531 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R531 moderately to leave buffer against forecast error

  🟢 [LOW] R533 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R533 moderately to leave buffer against forecast error

  🟢 [LOW] R534 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R534 moderately to leave buffer against forecast error

  🟢 [LOW] R536 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R536 moderately to leave buffer against forecast error

  🟢 [LOW] R541 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R541 moderately to leave buffer against forecast error

  🟢 [LOW] R566 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R566 moderately to leave buffer against forecast error

  🟢 [LOW] R57 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R57 moderately to leave buffer against forecast error

  🟢 [LOW] R576 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R576 moderately to leave buffer against forecast error

  🟢 [LOW] R583 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R583 moderately to leave buffer against forecast error

  🟢 [LOW] R59 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R59 moderately to leave buffer against forecast error

  🟢 [LOW] R601 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R601 moderately to leave buffer against forecast error

  🟢 [LOW] R603 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R603 moderately to leave buffer against forecast error

  🟢 [LOW] R604 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R604 moderately to leave buffer against forecast error

  🟢 [LOW] R605 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R605 moderately to leave buffer against forecast error

  🟢 [LOW] R606 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R606 moderately to leave buffer against forecast error

  🟢 [LOW] R611 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R611 moderately to leave buffer against forecast error

  🟢 [LOW] R621 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R621 moderately to leave buffer against forecast error

  🟢 [LOW] R631 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R631 moderately to leave buffer against forecast error

  🟢 [LOW] R641 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R641 moderately to leave buffer against forecast error

  🟢 [LOW] R65 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R65 moderately to leave buffer against forecast error

  🟢 [LOW] R69 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R69 moderately to leave buffer against forecast error

  🟢 [LOW] R70 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R70 moderately to leave buffer against forecast error

  🟢 [LOW] R72 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R72 moderately to leave buffer against forecast error

  🟢 [LOW] R74 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R74 moderately to leave buffer against forecast error

  🟢 [LOW] R76 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R76 moderately to leave buffer against forecast error

  🟢 [LOW] R78 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R78 moderately to leave buffer against forecast error

  🟢 [LOW] R81 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R81 moderately to leave buffer against forecast error

  🟢 [LOW] R83 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R83 moderately to leave buffer against forecast error

  🟢 [LOW] R87 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R87 moderately to leave buffer against forecast error

  🟢 [LOW] R142 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R142 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R24 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R24 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R30 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R30 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R49 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R49 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R56 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R56 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R571 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R571 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R64 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R64 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R86 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R86 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R79 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R79 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R71 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R71 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R77 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R77 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R80 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R80 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R58 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R58 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R73 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R73 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R148 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R148 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R553 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R553 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R554 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R554 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R68 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R68 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R82 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R82 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R561 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R561 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R551 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R551 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R581 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R581 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R591 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R591 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R711 (sensitivity=0.319)
    Evidence: Maximum dual change is 79.7, mean dual change is 79.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R711 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R167 (sensitivity=0.300)

  🟢 [LOW] R173 (sensitivity=0.300)

  🟢 [LOW] R291 (sensitivity=0.300)

  🟢 [LOW] R45 (sensitivity=0.300)

  🟢 [LOW] R482 (sensitivity=0.300)

  🟢 [LOW] R483 (sensitivity=0.300)

  🟢 [LOW] R484 (sensitivity=0.300)

  🟢 [LOW] R485 (sensitivity=0.300)

  🟢 [LOW] R486 (sensitivity=0.300)

  🟢 [LOW] R593 (sensitivity=0.300)

  🟢 [LOW] R594 (sensitivity=0.300)

  🟢 [LOW] R595 (sensitivity=0.300)

  🟢 [LOW] R596 (sensitivity=0.300)

[Overall Diagnosis]
  Highly sensitive constraints: ['R168', 'R170', 'R172']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-339.73) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250411 (|objective_diff|=427,839.17)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 444,926.84
  Actual scenario: 17,087.67
  Difference: -427,839.17 (-96.2%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R563
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=704.96, mean=704.96
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: Maximum dual change is 705.0, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [2] R77
      Sensitivity score: 0.621 | Priority: MEDIUM
      Dual change: max=65.36, mean=65.36
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: Maximum dual change is 65.4, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [3] R543
      Sensitivity score: 0.408 | Priority: MEDIUM
      Dual change: max=11.97, mean=11.97
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [4] R707
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=8790.84, mean=8790.84
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 8790.8, indicating that forecast error materially changed the marginal value of this constraint

  [5] R708
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=8790.84, mean=8790.84
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 8790.8, indicating that forecast error materially changed the marginal value of this constraint

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 2.08
    Dominant constraint: R563 (contribution 0.0%)

  P_c:
    Maximum change: 25.00, mean change: 3.03
    Dominant constraint: R563 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 2.44
    Dominant constraint: R563 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.12
    Dominant constraint: R563 (contribution 0.0%)

  E:
    Maximum change: 26.88, mean change: 1.94
    Dominant constraint: R563 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 63 of 63 suggestions

  🔴 [HIGH] R563 (sensitivity=0.760)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 705.0, mean dual change is 705.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of R563 moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to R563 in the objective to reduce sensitivity to forecast error

  🟡 [MEDIUM] R77 (sensitivity=0.621)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 65.4, mean dual change is 65.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of R77 moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to R77 in the objective to reduce sensitivity to forecast error

  🟡 [MEDIUM] R543 (sensitivity=0.408)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R543 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R707 (sensitivity=0.400)
    Evidence: Maximum dual change is 8790.8, mean dual change is 8790.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R707 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R708 (sensitivity=0.400)
    Evidence: Maximum dual change is 8790.8, mean dual change is 8790.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R708 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R709 (sensitivity=0.400)
    Evidence: Maximum dual change is 8835.6, mean dual change is 8835.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R709 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R71 (sensitivity=0.400)
    Evidence: Maximum dual change is 3236.1, mean dual change is 3236.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R71 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R710 (sensitivity=0.400)
    Evidence: Maximum dual change is 8846.9, mean dual change is 8846.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R710 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R711 (sensitivity=0.400)
    Evidence: Maximum dual change is 475.0, mean dual change is 475.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R711 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R355 (sensitivity=0.370)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R355 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R455 (sensitivity=0.368)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R455 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R465 (sensitivity=0.364)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R465 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R418 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R418 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R430 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R430 moderately to leave buffer against forecast error

  🟢 [LOW] R475 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R475 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R365 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R365 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R572 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R572 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R130 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R130 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R552 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R552 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R542 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R542 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R427 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R427 moderately to leave buffer against forecast error

  🟢 [LOW] R412 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R412 moderately to leave buffer against forecast error

  🟢 [LOW] R511 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R511 moderately to leave buffer against forecast error

  🟢 [LOW] R159 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R159 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R139 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R139 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R361 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R361 moderately to leave buffer against forecast error

  🟢 [LOW] R129 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R129 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R148 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R148 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R152 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R152 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R133 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R133 moderately to leave buffer against forecast error

  🟢 [LOW] R381 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R381 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R267 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R267 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R277 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R277 moderately to leave buffer against forecast error

  🟢 [LOW] R22 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R22 moderately to leave buffer against forecast error

  🟢 [LOW] R24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R24 moderately to leave buffer against forecast error

  🟢 [LOW] R353 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R353 moderately to leave buffer against forecast error

  🟢 [LOW] R4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R4 moderately to leave buffer against forecast error

  🟢 [LOW] R422 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R422 moderately to leave buffer against forecast error

  🟢 [LOW] R564 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R564 moderately to leave buffer against forecast error

  🟢 [LOW] R565 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R565 moderately to leave buffer against forecast error

  🟢 [LOW] R566 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R566 moderately to leave buffer against forecast error

  🟢 [LOW] R571 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R571 moderately to leave buffer against forecast error

  🟢 [LOW] R581 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R581 moderately to leave buffer against forecast error

  🟢 [LOW] R75 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R75 moderately to leave buffer against forecast error

  🟢 [LOW] R91 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R91 moderately to leave buffer against forecast error

  🟢 [LOW] R23 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R23 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R25 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R25 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R5 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R5 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R76 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R76 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R90 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R90 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R426 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R426 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R544 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R544 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R545 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R545 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R546 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R546 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R74 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R74 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R641 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R641 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R611 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R611 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R621 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R621 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R631 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R631 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R712 (sensitivity=0.333)
    Evidence: Maximum dual change is 83.1, mean dual change is 83.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R712 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R157 (sensitivity=0.300)

  🟢 [LOW] R279 (sensitivity=0.300)

  🟢 [LOW] R601 (sensitivity=0.300)

[Overall Diagnosis]
  Highly sensitive constraints: ['R563']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+674.92) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250408 (|objective_diff|=378,173.70)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 402,226.91
  Actual scenario: 24,053.21
  Difference: -378,173.70 (-94.0%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R167
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=540.65, mean=540.65
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: Maximum dual change is 540.7, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [2] R544
      Sensitivity score: 0.595 | Priority: MEDIUM
      Dual change: max=58.87, mean=58.87
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: Maximum dual change is 58.9, indicating that forecast error materially changed the marginal value of this constraint; The actual scenario is binding for 1 more intervals than the forecast scenario

  [3] R533
      Sensitivity score: 0.467 | Priority: MEDIUM
      Dual change: max=26.72, mean=26.72
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [4] R552
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=2791.47, mean=2791.47
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint

  [5] R706
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=159.06, mean=159.06
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 159.1, indicating that forecast error materially changed the marginal value of this constraint

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 3.81
    Dominant constraint: R167 (contribution 0.0%)

  P_c:
    Maximum change: 100.00, mean change: 6.33
    Dominant constraint: R167 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 1.88
    Dominant constraint: R167 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.12
    Dominant constraint: R167 (contribution 0.0%)

  E:
    Maximum change: 41.99, mean change: 5.16
    Dominant constraint: R167 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 77 of 77 suggestions

  🔴 [HIGH] R167 (sensitivity=0.760)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 540.7, mean dual change is 540.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of R167 moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to R167 in the objective to reduce sensitivity to forecast error

  🟡 [MEDIUM] R544 (sensitivity=0.595)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    Evidence: Maximum dual change is 58.9, mean dual change is 58.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Tighten] Add a safety margin to R544 to prevent forecast error from causing the constraint to be overlooked
    -> [Objective improvement] Introduce a robustness penalty related to R544 in the objective to reduce sensitivity to forecast error

  🟡 [MEDIUM] R533 (sensitivity=0.467)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R533 moderately to leave buffer against forecast error

  🟢 [LOW] R552 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R552 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R706 (sensitivity=0.400)
    Evidence: Maximum dual change is 159.1, mean dual change is 159.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R706 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R707 (sensitivity=0.400)
    Evidence: Maximum dual change is 159.1, mean dual change is 159.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R707 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R708 (sensitivity=0.400)
    Evidence: Maximum dual change is 4138.0, mean dual change is 4138.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R708 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R709 (sensitivity=0.400)
    Evidence: Maximum dual change is 4138.0, mean dual change is 4138.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R709 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R710 (sensitivity=0.400)
    Evidence: Maximum dual change is 4138.0, mean dual change is 4138.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R710 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R711 (sensitivity=0.400)
    Evidence: Maximum dual change is 185.9, mean dual change is 185.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R711 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R712 (sensitivity=0.400)
    Evidence: Maximum dual change is 125.3, mean dual change is 125.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R712 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R713 (sensitivity=0.400)
    Evidence: Maximum dual change is 113.6, mean dual change is 113.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R713 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R77 (sensitivity=0.400)
    Evidence: Maximum dual change is 143.4, mean dual change is 143.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R77 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R535 (sensitivity=0.392)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R535 moderately to leave buffer against forecast error

  🟢 [LOW] R550 (sensitivity=0.382)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R550 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R430 (sensitivity=0.367)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R430 moderately to leave buffer against forecast error

  🟢 [LOW] R129 (sensitivity=0.365)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R129 moderately to leave buffer against forecast error

  🟢 [LOW] R166 (sensitivity=0.365)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R166 moderately to leave buffer against forecast error

  🟢 [LOW] R260 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R260 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R572 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R572 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R548 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R548 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R157 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R157 moderately to leave buffer against forecast error

  🟢 [LOW] R562 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R562 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R547 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R547 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R378 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R378 moderately to leave buffer against forecast error

  🟢 [LOW] R133 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R133 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R377 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R377 moderately to leave buffer against forecast error

  🟢 [LOW] R358 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R358 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R549 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R549 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R238 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R238 moderately to leave buffer against forecast error

  🟢 [LOW] R105 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R105 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R379 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R379 moderately to leave buffer against forecast error

  🟢 [LOW] R357 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R357 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R239 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R239 moderately to leave buffer against forecast error

  🟢 [LOW] R359 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R359 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R501 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R501 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R381 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R381 moderately to leave buffer against forecast error

  🟢 [LOW] R10 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R10 moderately to leave buffer against forecast error

  🟢 [LOW] R281 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R281 moderately to leave buffer against forecast error

  🟢 [LOW] R321 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R321 moderately to leave buffer against forecast error

  🟢 [LOW] R324 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R324 moderately to leave buffer against forecast error

  🟢 [LOW] R325 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R325 moderately to leave buffer against forecast error

  🟢 [LOW] R326 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R326 moderately to leave buffer against forecast error

  🟢 [LOW] R534 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R534 moderately to leave buffer against forecast error

  🟢 [LOW] R536 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R536 moderately to leave buffer against forecast error

  🟢 [LOW] R553 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R553 moderately to leave buffer against forecast error

  🟢 [LOW] R554 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R554 moderately to leave buffer against forecast error

  🟢 [LOW] R555 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R555 moderately to leave buffer against forecast error

  🟢 [LOW] R556 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R556 moderately to leave buffer against forecast error

  🟢 [LOW] R6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R6 moderately to leave buffer against forecast error

  🟢 [LOW] R69 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R69 moderately to leave buffer against forecast error

  🟢 [LOW] R70 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R70 moderately to leave buffer against forecast error

  🟢 [LOW] R75 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R75 moderately to leave buffer against forecast error

  🟢 [LOW] R91 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R91 moderately to leave buffer against forecast error

  🟢 [LOW] R11 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R11 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R551 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R551 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R7 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R7 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R90 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R90 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R74 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R74 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R543 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R543 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R546 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R546 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R68 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R68 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R334 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R334 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R335 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R335 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R336 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R336 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R611 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R611 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R621 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R621 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R631 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R631 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R705 (sensitivity=0.343)
    Evidence: Maximum dual change is 85.7, mean dual change is 85.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R705 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R13 (sensitivity=0.300)

  🟢 [LOW] R141 (sensitivity=0.300)

  🟢 [LOW] R241 (sensitivity=0.300)

  🟢 [LOW] R563 (sensitivity=0.300)

  🟢 [LOW] R564 (sensitivity=0.300)

  🟢 [LOW] R565 (sensitivity=0.300)

  🟢 [LOW] R566 (sensitivity=0.300)

  🟢 [LOW] R601 (sensitivity=0.300)

[Overall Diagnosis]
  Highly sensitive constraints: ['R167']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+364.88) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250422 (|objective_diff|=364,913.39)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 376,005.13
  Actual scenario: 11,091.74
  Difference: -364,913.39 (-97.0%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R168
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=116.67, mean=116.67
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: Maximum dual change is 116.7, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [2] R169
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=2757.01, mean=2757.01
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: Maximum dual change is 2757.0, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [3] R170
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=116.49, mean=116.49
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: Maximum dual change is 116.5, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [4] R166
      Sensitivity score: 0.619 | Priority: MEDIUM
      Dual change: max=64.68, mean=64.68
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: Maximum dual change is 64.7, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [5] R552
      Sensitivity score: 0.567 | Priority: MEDIUM
      Dual change: max=51.79, mean=51.79
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: Maximum dual change is 51.8, indicating that forecast error materially changed the marginal value of this constraint; The actual scenario is binding for 1 more intervals than the forecast scenario

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 6.02
    Dominant constraint: R168 (contribution 0.0%)

  P_c:
    Maximum change: 100.00, mean change: 5.82
    Dominant constraint: R168 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 4.04
    Dominant constraint: R168 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.29
    Dominant constraint: R169 (contribution 35.1%)

  E:
    Maximum change: 45.00, mean change: 11.88
    Dominant constraint: R168 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 115 of 115 suggestions

  🔴 [HIGH] R168 (sensitivity=0.760)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 116.7, mean dual change is 116.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of R168 moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to R168 in the objective to reduce sensitivity to forecast error

  🔴 [HIGH] R169 (sensitivity=0.760)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 2757.0, mean dual change is 2757.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of R169 moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to R169 in the objective to reduce sensitivity to forecast error

  🔴 [HIGH] R170 (sensitivity=0.760)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 116.5, mean dual change is 116.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of R170 moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to R170 in the objective to reduce sensitivity to forecast error

  🟡 [MEDIUM] R166 (sensitivity=0.619)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 64.7, mean dual change is 64.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of R166 moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to R166 in the objective to reduce sensitivity to forecast error

  🟡 [MEDIUM] R552 (sensitivity=0.567)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    Evidence: Maximum dual change is 51.8, mean dual change is 51.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Tighten] Add a safety margin to R552 to prevent forecast error from causing the constraint to be overlooked
    -> [Objective improvement] Introduce a robustness penalty related to R552 in the objective to reduce sensitivity to forecast error

  🟡 [MEDIUM] R584 (sensitivity=0.511)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R584 moderately to leave buffer against forecast error

  🟡 [MEDIUM] R172 (sensitivity=0.411)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R172 moderately to leave buffer against forecast error

  🟢 [LOW] R707 (sensitivity=0.400)
    Evidence: Maximum dual change is 845.7, mean dual change is 845.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R707 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R708 (sensitivity=0.400)
    Evidence: Maximum dual change is 1427.7, mean dual change is 1427.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R708 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R709 (sensitivity=0.400)
    Evidence: Maximum dual change is 1427.7, mean dual change is 1427.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R709 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R710 (sensitivity=0.400)
    Evidence: Maximum dual change is 249.3, mean dual change is 249.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R710 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R706 (sensitivity=0.383)
    Evidence: Maximum dual change is 95.7, mean dual change is 95.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R706 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R535 (sensitivity=0.379)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R535 moderately to leave buffer against forecast error

  🟢 [LOW] R533 (sensitivity=0.378)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R533 moderately to leave buffer against forecast error

  🟢 [LOW] R515 (sensitivity=0.368)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R515 moderately to leave buffer against forecast error

  🟢 [LOW] R560 (sensitivity=0.367)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R560 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R465 (sensitivity=0.366)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R465 moderately to leave buffer against forecast error

  🟢 [LOW] R545 (sensitivity=0.364)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R545 moderately to leave buffer against forecast error

  🟢 [LOW] R485 (sensitivity=0.364)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R485 moderately to leave buffer against forecast error

  🟢 [LOW] R475 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R475 moderately to leave buffer against forecast error

  🟢 [LOW] R141 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R141 moderately to leave buffer against forecast error

  🟢 [LOW] R395 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R395 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R420 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R420 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R510 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R510 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R417 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R417 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R171 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R171 moderately to leave buffer against forecast error

  🟢 [LOW] R557 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R557 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R568 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R568 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R558 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R558 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R542 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R542 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R566 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R566 moderately to leave buffer against forecast error

  🟢 [LOW] R419 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R419 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R572 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R572 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R562 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R562 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R559 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R559 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R567 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R567 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R569 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R569 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R576 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R576 moderately to leave buffer against forecast error

  🟢 [LOW] R136 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R136 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R160 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R160 moderately to leave buffer against forecast error

  🟢 [LOW] R100 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R100 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R150 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R150 moderately to leave buffer against forecast error

  🟢 [LOW] R152 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R152 moderately to leave buffer against forecast error

  🟢 [LOW] R154 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R154 moderately to leave buffer against forecast error

  🟢 [LOW] R156 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R156 moderately to leave buffer against forecast error

  🟢 [LOW] R502 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R502 moderately to leave buffer against forecast error

  🟢 [LOW] R382 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R382 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R167 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R167 moderately to leave buffer against forecast error

  🟢 [LOW] R551 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R551 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R443 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R443 moderately to leave buffer against forecast error

  🟢 [LOW] R130 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R130 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R132 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R132 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R472 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R472 moderately to leave buffer against forecast error

  🟢 [LOW] R0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R0 moderately to leave buffer against forecast error

  🟢 [LOW] R146 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R146 moderately to leave buffer against forecast error

  🟢 [LOW] R158 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R158 moderately to leave buffer against forecast error

  🟢 [LOW] R29 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R29 moderately to leave buffer against forecast error

  🟢 [LOW] R462 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R462 moderately to leave buffer against forecast error

  🟢 [LOW] R493 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R493 moderately to leave buffer against forecast error

  🟢 [LOW] R5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R5 moderately to leave buffer against forecast error

  🟢 [LOW] R512 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R512 moderately to leave buffer against forecast error

  🟢 [LOW] R52 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R52 moderately to leave buffer against forecast error

  🟢 [LOW] R534 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R534 moderately to leave buffer against forecast error

  🟢 [LOW] R536 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R536 moderately to leave buffer against forecast error

  🟢 [LOW] R54 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R54 moderately to leave buffer against forecast error

  🟢 [LOW] R546 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R546 moderately to leave buffer against forecast error

  🟢 [LOW] R565 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R565 moderately to leave buffer against forecast error

  🟢 [LOW] R575 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R575 moderately to leave buffer against forecast error

  🟢 [LOW] R583 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R583 moderately to leave buffer against forecast error

  🟢 [LOW] R585 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R585 moderately to leave buffer against forecast error

  🟢 [LOW] R586 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R586 moderately to leave buffer against forecast error

  🟢 [LOW] R591 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R591 moderately to leave buffer against forecast error

  🟢 [LOW] R601 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R601 moderately to leave buffer against forecast error

  🟢 [LOW] R611 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R611 moderately to leave buffer against forecast error

  🟢 [LOW] R64 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R64 moderately to leave buffer against forecast error

  🟢 [LOW] R69 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R69 moderately to leave buffer against forecast error

  🟢 [LOW] R70 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R70 moderately to leave buffer against forecast error

  🟢 [LOW] R72 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R72 moderately to leave buffer against forecast error

  🟢 [LOW] R74 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R74 moderately to leave buffer against forecast error

  🟢 [LOW] R79 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R79 moderately to leave buffer against forecast error

  🟢 [LOW] R83 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R83 moderately to leave buffer against forecast error

  🟢 [LOW] R85 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R85 moderately to leave buffer against forecast error

  🟢 [LOW] R88 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R88 moderately to leave buffer against forecast error

  🟢 [LOW] R1 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R1 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R28 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R28 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R53 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R53 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R55 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R55 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R561 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R561 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R65 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R65 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R82 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R82 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R89 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R89 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R71 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R71 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R84 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R84 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R75 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R75 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R4 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R4 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R363 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R363 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R373 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R373 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R553 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R553 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R554 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R554 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R68 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R68 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R78 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R78 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R43 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R43 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R571 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R571 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R381 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R381 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R173 (sensitivity=0.300)

  🟢 [LOW] R214 (sensitivity=0.300)

  🟢 [LOW] R215 (sensitivity=0.300)

  🟢 [LOW] R216 (sensitivity=0.300)

  🟢 [LOW] R371 (sensitivity=0.300)

  🟢 [LOW] R401 (sensitivity=0.300)

  🟢 [LOW] R408 (sensitivity=0.300)

  🟢 [LOW] R613 (sensitivity=0.300)

  🟢 [LOW] R614 (sensitivity=0.300)

  🟢 [LOW] R615 (sensitivity=0.300)

  🟢 [LOW] R616 (sensitivity=0.300)

[Overall Diagnosis]
  Highly sensitive constraints: ['R168', 'R169', 'R170']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-191.15) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250416 (|objective_diff|=351,055.67)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 364,028.40
  Actual scenario: 12,972.72
  Difference: -351,055.67 (-96.4%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R70
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=144.06, mean=144.06
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: Maximum dual change is 144.1, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [2] R77
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=388.67, mean=388.67
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: Maximum dual change is 388.7, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [3] R552
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=736.44, mean=736.44
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 736.4, indicating that forecast error materially changed the marginal value of this constraint

  [4] R707
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=412.37, mean=412.37
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 412.4, indicating that forecast error materially changed the marginal value of this constraint

  [5] R708
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=6978.68, mean=6978.68
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 6978.7, indicating that forecast error materially changed the marginal value of this constraint

[Decision Change Attribution]

  P_d:
    Maximum change: 33.70, mean change: 1.40
    Dominant constraint: R70 (contribution 0.0%)

  P_c:
    Maximum change: 90.33, mean change: 7.41
    Dominant constraint: R70 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 1.95
    Dominant constraint: R70 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.08
    Dominant constraint: R70 (contribution 0.0%)

  E:
    Maximum change: 42.00, mean change: 4.40
    Dominant constraint: R70 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 79 of 79 suggestions

  🔴 [HIGH] R70 (sensitivity=0.760)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 144.1, mean dual change is 144.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of R70 moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to R70 in the objective to reduce sensitivity to forecast error

  🔴 [HIGH] R77 (sensitivity=0.760)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 388.7, mean dual change is 388.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of R77 moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to R77 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R552 (sensitivity=0.400)
    Evidence: Maximum dual change is 736.4, mean dual change is 736.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R552 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R707 (sensitivity=0.400)
    Evidence: Maximum dual change is 412.4, mean dual change is 412.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R707 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R708 (sensitivity=0.400)
    Evidence: Maximum dual change is 6978.7, mean dual change is 6978.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R708 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R709 (sensitivity=0.400)
    Evidence: Maximum dual change is 6978.7, mean dual change is 6978.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R709 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R710 (sensitivity=0.400)
    Evidence: Maximum dual change is 6986.7, mean dual change is 6986.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R710 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R711 (sensitivity=0.400)
    Evidence: Maximum dual change is 490.5, mean dual change is 490.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R711 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R712 (sensitivity=0.400)
    Evidence: Maximum dual change is 168.8, mean dual change is 168.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R712 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R713 (sensitivity=0.400)
    Evidence: Maximum dual change is 122.9, mean dual change is 122.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R713 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R714 (sensitivity=0.400)
    Evidence: Maximum dual change is 108.9, mean dual change is 108.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R714 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R715 (sensitivity=0.400)
    Evidence: Maximum dual change is 108.5, mean dual change is 108.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R715 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R157 (sensitivity=0.370)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R157 moderately to leave buffer against forecast error

  🟢 [LOW] R500 (sensitivity=0.370)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R500 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R480 (sensitivity=0.365)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R480 moderately to leave buffer against forecast error

  🟢 [LOW] R153 (sensitivity=0.365)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R153 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R499 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R499 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R465 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R465 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R562 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R562 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R455 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R455 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R151 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R151 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R468 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R468 moderately to leave buffer against forecast error

  🟢 [LOW] R498 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R498 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R485 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R485 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R117 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R117 moderately to leave buffer against forecast error

  🟢 [LOW] R113 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R113 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R478 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R478 moderately to leave buffer against forecast error

  🟢 [LOW] R298 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R298 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R145 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R145 moderately to leave buffer against forecast error

  🟢 [LOW] R439 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R439 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R479 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R479 moderately to leave buffer against forecast error

  🟢 [LOW] R469 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R469 moderately to leave buffer against forecast error

  🟢 [LOW] R437 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R437 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R278 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R278 moderately to leave buffer against forecast error

  🟢 [LOW] R497 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R497 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R149 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R149 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R572 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R572 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R457 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R457 moderately to leave buffer against forecast error

  🟢 [LOW] R582 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R582 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R542 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R542 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R467 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R467 moderately to leave buffer against forecast error

  🟢 [LOW] R477 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R477 moderately to leave buffer against forecast error

  🟢 [LOW] R277 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R277 moderately to leave buffer against forecast error

  🟢 [LOW] R297 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R297 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R299 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R299 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R279 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R279 moderately to leave buffer against forecast error

  🟢 [LOW] R461 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R461 moderately to leave buffer against forecast error

  🟢 [LOW] R441 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R441 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R134 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R134 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R471 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R471 moderately to leave buffer against forecast error

  🟢 [LOW] R481 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R481 moderately to leave buffer against forecast error

  🟢 [LOW] R140 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R140 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R301 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R301 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R148 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R148 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R281 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R281 moderately to leave buffer against forecast error

  🟢 [LOW] R22 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R22 moderately to leave buffer against forecast error

  🟢 [LOW] R581 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R581 moderately to leave buffer against forecast error

  🟢 [LOW] R591 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R591 moderately to leave buffer against forecast error

  🟢 [LOW] R61 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R61 moderately to leave buffer against forecast error

  🟢 [LOW] R92 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R92 moderately to leave buffer against forecast error

  🟢 [LOW] R23 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R23 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R71 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R71 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R76 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R76 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R93 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R93 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R150 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R150 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R154 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R154 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R383 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R383 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R413 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R413 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R641 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R641 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R611 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R611 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R619 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R619 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R621 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R621 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R629 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R629 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R631 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R631 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R563 (sensitivity=0.300)

  🟢 [LOW] R564 (sensitivity=0.300)

  🟢 [LOW] R565 (sensitivity=0.300)

  🟢 [LOW] R566 (sensitivity=0.300)

  🟢 [LOW] R601 (sensitivity=0.300)

[Overall Diagnosis]
  Highly sensitive constraints: ['R70', 'R77']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+525.11) and is the main trigger of constraint sensitivity

[Top 150 Constraint Attribution Report Across Remaining Periods]
  Aggregated from 24 remaining periods; showing top 150 of 720 constraints by average sensitivity.

  [1] R708
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=2326.684, dual_mean=2326.684, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Maximum dual change is 1070.7, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [2] R709
    Average sensitivity: 0.384 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=2419.642, dual_mean=2419.642, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [3] R710
    Average sensitivity: 0.375 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=1985.152, dual_mean=1985.152, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [4] R707
    Average sensitivity: 0.364 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=741.147, dual_mean=741.147, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [5] R556
    Average sensitivity: 0.324 | Max sensitivity: 0.760 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=61.266, dual_mean=61.266, binding=0.667, slack_max_ratio=14611155.394, slack_mean_ratio=14611155.394
    Priority counts: HIGH=1, MEDIUM=0, LOW=23
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [6] R70
    Average sensitivity: 0.319 | Max sensitivity: 0.760 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=54.378, dual_mean=54.378, binding=0.708, slack_max_ratio=45107235.699, slack_mean_ratio=45107235.699
    Priority counts: HIGH=1, MEDIUM=0, LOW=23
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [7] R553
    Average sensitivity: 0.315 | Max sensitivity: 0.372 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.239, dual_mean=0.239, binding=0.792, slack_max_ratio=10389337.311, slack_mean_ratio=10389337.311
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [8] R554
    Average sensitivity: 0.310 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=5.497, dual_mean=5.497, binding=0.708, slack_max_ratio=10389337.254, slack_mean_ratio=10389337.254
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [9] R555
    Average sensitivity: 0.309 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=28.128, dual_mean=28.128, binding=0.667, slack_max_ratio=14611155.394, slack_mean_ratio=14611155.394
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [10] R565
    Average sensitivity: 0.305 | Max sensitivity: 0.551 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=5.706, dual_mean=5.706, binding=0.542, slack_max_ratio=20494130.855, slack_mean_ratio=20494130.855
    Priority counts: HIGH=0, MEDIUM=1, LOW=23
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [11] R566
    Average sensitivity: 0.304 | Max sensitivity: 0.550 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=5.229, dual_mean=5.229, binding=0.542, slack_max_ratio=20494130.855, slack_mean_ratio=20494130.855
    Priority counts: HIGH=0, MEDIUM=1, LOW=23
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [12] R552
    Average sensitivity: 0.292 | Max sensitivity: 0.432 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=68.513, dual_mean=68.513, binding=0.500, slack_max_ratio=0.500, slack_mean_ratio=0.500
    Priority counts: HIGH=0, MEDIUM=2, LOW=22
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [13] R77
    Average sensitivity: 0.288 | Max sensitivity: 0.760 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=26.927, dual_mean=26.927, binding=0.667, slack_max_ratio=45827980.785, slack_mean_ratio=45827980.785
    Priority counts: HIGH=2, MEDIUM=1, LOW=21
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [14] R170
    Average sensitivity: 0.268 | Max sensitivity: 0.760 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=54.690, dual_mean=54.690, binding=0.417, slack_max_ratio=15593279.545, slack_mean_ratio=15593279.545
    Priority counts: HIGH=4, MEDIUM=4, LOW=16
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [15] R564
    Average sensitivity: 0.264 | Max sensitivity: 0.760 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=104.528, dual_mean=104.528, binding=0.333, slack_max_ratio=9706319.087, slack_mean_ratio=9706319.087
    Priority counts: HIGH=2, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [16] R545
    Average sensitivity: 0.263 | Max sensitivity: 0.404 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=2.296, dual_mean=2.296, binding=0.625, slack_max_ratio=16649759.430, slack_mean_ratio=16649759.430
    Priority counts: HIGH=0, MEDIUM=1, LOW=23
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [17] R563
    Average sensitivity: 0.261 | Max sensitivity: 0.382 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.397, dual_mean=0.397, binding=0.500, slack_max_ratio=9706319.062, slack_mean_ratio=9706319.062
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [18] R706
    Average sensitivity: 0.261 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=77.011, dual_mean=77.011, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [19] R74
    Average sensitivity: 0.257 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=25371145.685, slack_mean_ratio=25371145.685
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [20] R711
    Average sensitivity: 0.252 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=179.336, dual_mean=179.336, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [21] R172
    Average sensitivity: 0.251 | Max sensitivity: 0.760 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=37.129, dual_mean=37.129, binding=0.375, slack_max_ratio=16666666.843, slack_mean_ratio=16666666.843
    Priority counts: HIGH=2, MEDIUM=3, LOW=19
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [22] R168
    Average sensitivity: 0.250 | Max sensitivity: 0.760 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=32.673, dual_mean=32.673, binding=0.375, slack_max_ratio=17977551.634, slack_mean_ratio=17977551.634
    Priority counts: HIGH=4, MEDIUM=5, LOW=15
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [23] R166
    Average sensitivity: 0.250 | Max sensitivity: 0.760 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=13.414, dual_mean=13.414, binding=0.500, slack_max_ratio=20833333.479, slack_mean_ratio=20833333.479
    Priority counts: HIGH=1, MEDIUM=4, LOW=19
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [24] R562
    Average sensitivity: 0.249 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=71.967, dual_mean=71.967, binding=0.500, slack_max_ratio=0.500, slack_mean_ratio=0.500
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [25] R546
    Average sensitivity: 0.248 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.625, slack_max_ratio=14566426.119, slack_mean_ratio=14566426.119
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [26] R572
    Average sensitivity: 0.245 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=20.138, dual_mean=20.138, binding=0.583, slack_max_ratio=0.583, slack_mean_ratio=0.583
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [27] R71
    Average sensitivity: 0.243 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=106.190, dual_mean=106.190, binding=0.583, slack_max_ratio=8331995.635, slack_mean_ratio=8331995.635
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [28] R173
    Average sensitivity: 0.242 | Max sensitivity: 0.760 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=74.997, dual_mean=74.997, binding=0.333, slack_max_ratio=29153289.129, slack_mean_ratio=29153289.129
    Priority counts: HIGH=3, MEDIUM=2, LOW=19
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [29] R581
    Average sensitivity: 0.235 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.583, slack_max_ratio=2754.977, slack_mean_ratio=2754.977
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [30] R542
    Average sensitivity: 0.234 | Max sensitivity: 0.760 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=146.400, dual_mean=146.400, binding=0.417, slack_max_ratio=0.417, slack_mean_ratio=0.417
    Priority counts: HIGH=1, MEDIUM=2, LOW=21
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [31] R544
    Average sensitivity: 0.228 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=8333333.827, slack_mean_ratio=8333333.827
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [32] R543
    Average sensitivity: 0.228 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=11.157, dual_mean=11.157, binding=0.417, slack_max_ratio=4166667.250, slack_mean_ratio=4166667.250
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [33] R68
    Average sensitivity: 0.225 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=14583333.817, slack_mean_ratio=14583333.817
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [34] R551
    Average sensitivity: 0.225 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.001, dual_mean=0.001, binding=0.625, slack_max_ratio=0.625, slack_mean_ratio=0.625
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [35] R76
    Average sensitivity: 0.225 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.625, slack_max_ratio=26385723.883, slack_mean_ratio=26385723.883
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [36] R72
    Average sensitivity: 0.222 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=22971818.722, slack_mean_ratio=22971818.722
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [37] R167
    Average sensitivity: 0.220 | Max sensitivity: 0.760 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=72.721, dual_mean=72.721, binding=0.292, slack_max_ratio=29158640.779, slack_mean_ratio=29158640.779
    Priority counts: HIGH=4, MEDIUM=1, LOW=19
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [38] R641
    Average sensitivity: 0.218 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.583, slack_max_ratio=21411.612, slack_mean_ratio=21411.612
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [39] R575
    Average sensitivity: 0.216 | Max sensitivity: 0.651 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=8.054, dual_mean=8.054, binding=0.458, slack_max_ratio=20135723.657, slack_mean_ratio=20135723.657
    Priority counts: HIGH=0, MEDIUM=4, LOW=20
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [40] R533
    Average sensitivity: 0.212 | Max sensitivity: 0.412 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.585, dual_mean=0.585, binding=0.583, slack_max_ratio=24291967.802, slack_mean_ratio=24291967.802
    Priority counts: HIGH=0, MEDIUM=1, LOW=23
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [41] R712
    Average sensitivity: 0.210 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=70.957, dual_mean=70.957, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [42] R534
    Average sensitivity: 0.208 | Max sensitivity: 0.492 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=1.398, dual_mean=1.398, binding=0.458, slack_max_ratio=18041968.016, slack_mean_ratio=18041968.016
    Priority counts: HIGH=0, MEDIUM=1, LOW=23
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [43] R591
    Average sensitivity: 0.205 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=2702.759, slack_mean_ratio=2702.759
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [44] R536
    Average sensitivity: 0.203 | Max sensitivity: 0.368 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.096, dual_mean=0.096, binding=0.458, slack_max_ratio=18041968.016, slack_mean_ratio=18041968.016
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [45] R601
    Average sensitivity: 0.201 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.542, slack_max_ratio=14720.532, slack_mean_ratio=14720.532
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [46] R535
    Average sensitivity: 0.201 | Max sensitivity: 0.495 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=5.765, dual_mean=5.765, binding=0.458, slack_max_ratio=18041967.887, slack_mean_ratio=18041967.887
    Priority counts: HIGH=0, MEDIUM=4, LOW=20
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [47] R169
    Average sensitivity: 0.201 | Max sensitivity: 0.760 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=114.380, dual_mean=114.380, binding=0.333, slack_max_ratio=33333334.433, slack_mean_ratio=33333334.433
    Priority counts: HIGH=3, MEDIUM=2, LOW=19
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [48] R576
    Average sensitivity: 0.200 | Max sensitivity: 0.652 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=7.883, dual_mean=7.883, binding=0.417, slack_max_ratio=18052390.322, slack_mean_ratio=18052390.322
    Priority counts: HIGH=0, MEDIUM=4, LOW=20
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [49] R381
    Average sensitivity: 0.198 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.001, dual_mean=0.001, binding=0.333, slack_max_ratio=3360226.869, slack_mean_ratio=3360226.869
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [50] R83
    Average sensitivity: 0.187 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=29161314.107, slack_mean_ratio=29161314.107
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [51] R621
    Average sensitivity: 0.184 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.458, slack_max_ratio=10706.106, slack_mean_ratio=10706.106
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [52] R69
    Average sensitivity: 0.183 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=32122264.365, slack_mean_ratio=32122264.365
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [53] R713
    Average sensitivity: 0.183 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=48.651, dual_mean=48.651, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [54] R439
    Average sensitivity: 0.180 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.063, dual_mean=0.063, binding=0.500, slack_max_ratio=4594504.985, slack_mean_ratio=4594504.985
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [55] R91
    Average sensitivity: 0.180 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=45829318.781, slack_mean_ratio=45829318.781
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [56] R24
    Average sensitivity: 0.180 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=33333333.500, slack_mean_ratio=33333333.500
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [57] R4
    Average sensitivity: 0.180 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=29166666.875, slack_mean_ratio=29166666.875
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [58] R5
    Average sensitivity: 0.180 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=20833333.625, slack_mean_ratio=20833333.625
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [59] R25
    Average sensitivity: 0.180 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=16665328.802, slack_mean_ratio=16665328.802
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [60] R82
    Average sensitivity: 0.180 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=18750000.292, slack_mean_ratio=18750000.292
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [61] R90
    Average sensitivity: 0.180 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=4166667.125, slack_mean_ratio=4166667.125
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [62] R85
    Average sensitivity: 0.172 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.458, slack_max_ratio=37489294.522, slack_mean_ratio=37489294.522
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [63] R7
    Average sensitivity: 0.171 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.458, slack_max_ratio=16666666.979, slack_mean_ratio=16666666.979
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [64] R705
    Average sensitivity: 0.171 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=43.504, dual_mean=43.504, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [65] R447
    Average sensitivity: 0.168 | Max sensitivity: 0.362 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.075, dual_mean=0.075, binding=0.417, slack_max_ratio=6250000.309, slack_mean_ratio=6250000.309
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [66] R171
    Average sensitivity: 0.167 | Max sensitivity: 0.760 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=40.749, dual_mean=40.749, binding=0.292, slack_max_ratio=29166666.707, slack_mean_ratio=29166666.707
    Priority counts: HIGH=3, MEDIUM=0, LOW=21
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [67] R714
    Average sensitivity: 0.167 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=42.790, dual_mean=42.790, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [68] R6
    Average sensitivity: 0.165 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.458, slack_max_ratio=29166666.833, slack_mean_ratio=29166666.833
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [69] R84
    Average sensitivity: 0.165 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.458, slack_max_ratio=6250000.375, slack_mean_ratio=6250000.375
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [70] R631
    Average sensitivity: 0.165 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.458, slack_max_ratio=8029.479, slack_mean_ratio=8029.479
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [71] R449
    Average sensitivity: 0.161 | Max sensitivity: 0.363 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.111, dual_mean=0.111, binding=0.417, slack_max_ratio=6250000.285, slack_mean_ratio=6250000.285
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [72] R79
    Average sensitivity: 0.158 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=33331995.245, slack_mean_ratio=33331995.245
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [73] R26
    Average sensitivity: 0.157 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=27359181.141, slack_mean_ratio=27359181.141
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [74] R80
    Average sensitivity: 0.154 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=8333333.688, slack_mean_ratio=8333333.688
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [75] R611
    Average sensitivity: 0.154 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=6766.467, slack_mean_ratio=6766.467
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [76] R137
    Average sensitivity: 0.152 | Max sensitivity: 0.370 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.175, dual_mean=0.175, binding=0.333, slack_max_ratio=4166667.095, slack_mean_ratio=4166667.095
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [77] R437
    Average sensitivity: 0.150 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.101, dual_mean=0.101, binding=0.417, slack_max_ratio=4594504.901, slack_mean_ratio=4594504.901
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [78] R78
    Average sensitivity: 0.150 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=8333333.667, slack_mean_ratio=8333333.667
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [79] R571
    Average sensitivity: 0.150 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=809342.412, slack_mean_ratio=809342.412
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [80] R160
    Average sensitivity: 0.149 | Max sensitivity: 0.366 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.099, dual_mean=0.099, binding=0.375, slack_max_ratio=18750000.088, slack_mean_ratio=18750000.088
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [81] R441
    Average sensitivity: 0.148 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.009, dual_mean=0.009, binding=0.333, slack_max_ratio=3205616.065, slack_mean_ratio=3205616.065
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [82] R715
    Average sensitivity: 0.148 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=37.094, dual_mean=37.094, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [83] R81
    Average sensitivity: 0.148 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=29155962.430, slack_mean_ratio=29155962.430
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [84] R159
    Average sensitivity: 0.146 | Max sensitivity: 0.364 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.126, dual_mean=0.126, binding=0.333, slack_max_ratio=8757436.362, slack_mean_ratio=8757436.362
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [85] R419
    Average sensitivity: 0.146 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.053, dual_mean=0.053, binding=0.333, slack_max_ratio=5009370.313, slack_mean_ratio=5009370.313
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [86] R511
    Average sensitivity: 0.145 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.002, dual_mean=0.002, binding=0.333, slack_max_ratio=1333808.995, slack_mean_ratio=1333808.995
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [87] R11
    Average sensitivity: 0.140 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=20831995.327, slack_mean_ratio=20831995.327
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [88] R451
    Average sensitivity: 0.136 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.017, dual_mean=0.017, binding=0.250, slack_max_ratio=1388889.381, slack_mean_ratio=1388889.381
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [89] R421
    Average sensitivity: 0.135 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.001, dual_mean=0.001, binding=0.250, slack_max_ratio=4335207.662, slack_mean_ratio=4335207.662
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [90] R22
    Average sensitivity: 0.135 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=37500000.000, slack_mean_ratio=37500000.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [91] R75
    Average sensitivity: 0.135 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=15857324.755, slack_mean_ratio=15857324.755
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [92] R27
    Average sensitivity: 0.135 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=4166667.000, slack_mean_ratio=4166667.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [93] R23
    Average sensitivity: 0.135 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=0.375, slack_mean_ratio=0.375
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [94] R561
    Average sensitivity: 0.135 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=0.375, slack_mean_ratio=0.375
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [95] R457
    Average sensitivity: 0.134 | Max sensitivity: 0.363 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.108, dual_mean=0.108, binding=0.292, slack_max_ratio=1388889.233, slack_mean_ratio=1388889.233
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [96] R361
    Average sensitivity: 0.133 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.003, dual_mean=0.003, binding=0.250, slack_max_ratio=4072024.436, slack_mean_ratio=4072024.436
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [97] R13
    Average sensitivity: 0.132 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=4166666.999, slack_mean_ratio=4166666.999
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [98] R525
    Average sensitivity: 0.131 | Max sensitivity: 0.393 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=2.705, dual_mean=2.705, binding=0.333, slack_max_ratio=16666666.667, slack_mean_ratio=16666666.667
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [99] R515
    Average sensitivity: 0.127 | Max sensitivity: 0.374 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=1.392, dual_mean=1.392, binding=0.333, slack_max_ratio=14583333.379, slack_mean_ratio=14583333.379
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [100] R65
    Average sensitivity: 0.127 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=28759854.581, slack_mean_ratio=28759854.581
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [101] R323
    Average sensitivity: 0.126 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.147, dual_mean=0.147, binding=0.250, slack_max_ratio=685334.773, slack_mean_ratio=685334.773
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [102] R92
    Average sensitivity: 0.126 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=27083333.396, slack_mean_ratio=27083333.396
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [103] R459
    Average sensitivity: 0.126 | Max sensitivity: 0.362 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.066, dual_mean=0.066, binding=0.250, slack_max_ratio=2430555.840, slack_mean_ratio=2430555.840
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [104] R15
    Average sensitivity: 0.123 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=4166666.969, slack_mean_ratio=4166666.969
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [105] R133
    Average sensitivity: 0.122 | Max sensitivity: 0.369 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.313, dual_mean=0.313, binding=0.250, slack_max_ratio=4166666.977, slack_mean_ratio=4166666.977
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [106] R558
    Average sensitivity: 0.120 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.062, dual_mean=0.062, binding=0.333, slack_max_ratio=0.333, slack_mean_ratio=0.333
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [107] R377
    Average sensitivity: 0.120 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.062, dual_mean=0.062, binding=0.333, slack_max_ratio=14422722.899, slack_mean_ratio=14422722.899
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [108] R578
    Average sensitivity: 0.120 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.059, dual_mean=0.059, binding=0.333, slack_max_ratio=2507783.251, slack_mean_ratio=2507783.251
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [109] R577
    Average sensitivity: 0.120 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.046, dual_mean=0.046, binding=0.333, slack_max_ratio=2507783.251, slack_mean_ratio=2507783.251
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [110] R461
    Average sensitivity: 0.120 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.001, dual_mean=0.001, binding=0.208, slack_max_ratio=2039735.120, slack_mean_ratio=2039735.120
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [111] R557
    Average sensitivity: 0.120 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.042, dual_mean=0.042, binding=0.333, slack_max_ratio=0.333, slack_mean_ratio=0.333
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [112] R579
    Average sensitivity: 0.120 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.038, dual_mean=0.038, binding=0.333, slack_max_ratio=2507783.251, slack_mean_ratio=2507783.251
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [113] R559
    Average sensitivity: 0.120 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.034, dual_mean=0.034, binding=0.333, slack_max_ratio=0.333, slack_mean_ratio=0.333
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [114] R593
    Average sensitivity: 0.120 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.016, dual_mean=0.016, binding=0.125, slack_max_ratio=6250000.509, slack_mean_ratio=6250000.509
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [115] R594
    Average sensitivity: 0.120 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.013, dual_mean=0.013, binding=0.125, slack_max_ratio=4166667.218, slack_mean_ratio=4166667.218
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [116] R93
    Average sensitivity: 0.120 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=4166666.958, slack_mean_ratio=4166666.958
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [117] R12
    Average sensitivity: 0.120 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=27641282.235, slack_mean_ratio=27641282.235
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [118] R14
    Average sensitivity: 0.120 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=28721416.662, slack_mean_ratio=28721416.662
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [119] R10
    Average sensitivity: 0.120 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=12500000.208, slack_mean_ratio=12500000.208
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [120] R163
    Average sensitivity: 0.120 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.117, dual_mean=0.117, binding=0.167, slack_max_ratio=11800979.164, slack_mean_ratio=11800979.164
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [121] R145
    Average sensitivity: 0.118 | Max sensitivity: 0.367 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.348, dual_mean=0.348, binding=0.292, slack_max_ratio=24975912.519, slack_mean_ratio=24975912.519
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [122] R162
    Average sensitivity: 0.118 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.127, dual_mean=0.127, binding=0.292, slack_max_ratio=14583333.394, slack_mean_ratio=14583333.394
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [123] R379
    Average sensitivity: 0.118 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.047, dual_mean=0.047, binding=0.292, slack_max_ratio=10930615.203, slack_mean_ratio=10930615.203
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [124] R371
    Average sensitivity: 0.118 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.001, dual_mean=0.001, binding=0.292, slack_max_ratio=8879473.645, slack_mean_ratio=8879473.645
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [125] R688
    Average sensitivity: 0.117 | Max sensitivity: 0.252 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=29.341, dual_mean=29.341, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [126] R573
    Average sensitivity: 0.117 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=4166667.023, slack_mean_ratio=4166667.023
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [127] R401
    Average sensitivity: 0.116 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.003, dual_mean=0.003, binding=0.208, slack_max_ratio=4262020.913, slack_mean_ratio=4262020.913
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [128] R141
    Average sensitivity: 0.116 | Max sensitivity: 0.363 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.243, dual_mean=0.243, binding=0.250, slack_max_ratio=8333333.658, slack_mean_ratio=8333333.658
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [129] R585
    Average sensitivity: 0.116 | Max sensitivity: 0.378 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.200, dual_mean=0.200, binding=0.250, slack_max_ratio=12500000.161, slack_mean_ratio=12500000.161
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [130] R19
    Average sensitivity: 0.114 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=7291666.906, slack_mean_ratio=7291666.906
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [131] R704
    Average sensitivity: 0.113 | Max sensitivity: 0.255 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=28.232, dual_mean=28.232, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [132] R431
    Average sensitivity: 0.112 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.008, dual_mean=0.008, binding=0.250, slack_max_ratio=4136163.940, slack_mean_ratio=4136163.940
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [133] R130
    Average sensitivity: 0.112 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.081, dual_mean=0.081, binding=0.292, slack_max_ratio=0.312, slack_mean_ratio=0.312
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [134] R18
    Average sensitivity: 0.111 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=20833333.438, slack_mean_ratio=20833333.438
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [135] R8
    Average sensitivity: 0.110 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=16666666.807, slack_mean_ratio=16666666.807
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [136] R717
    Average sensitivity: 0.110 | Max sensitivity: 0.328 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=27.381, dual_mean=27.381, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [137] R39
    Average sensitivity: 0.109 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=12500000.189, slack_mean_ratio=12500000.189
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [138] R718
    Average sensitivity: 0.109 | Max sensitivity: 0.328 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=27.187, dual_mean=27.187, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [139] R164
    Average sensitivity: 0.109 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.002, dual_mean=0.002, binding=0.250, slack_max_ratio=4166667.007, slack_mean_ratio=4166667.007
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [140] R129
    Average sensitivity: 0.108 | Max sensitivity: 0.363 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.164, dual_mean=0.164, binding=0.208, slack_max_ratio=0.317, slack_mean_ratio=0.317
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [141] R596
    Average sensitivity: 0.108 | Max sensitivity: 0.429 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.717, dual_mean=0.717, binding=0.083, slack_max_ratio=4166667.176, slack_mean_ratio=4166667.176
    Priority counts: HIGH=0, MEDIUM=1, LOW=23
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [142] R135
    Average sensitivity: 0.108 | Max sensitivity: 0.363 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.049, dual_mean=0.049, binding=0.167, slack_max_ratio=1749881.468, slack_mean_ratio=1749881.468
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [143] R580
    Average sensitivity: 0.108 | Max sensitivity: 0.380 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.666, dual_mean=0.666, binding=0.292, slack_max_ratio=848899.502, slack_mean_ratio=848899.502
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [144] R9
    Average sensitivity: 0.108 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=11764299.088, slack_mean_ratio=11764299.088
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [145] R716
    Average sensitivity: 0.108 | Max sensitivity: 0.328 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=26.890, dual_mean=26.890, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [146] R157
    Average sensitivity: 0.107 | Max sensitivity: 0.365 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.103, dual_mean=0.103, binding=0.208, slack_max_ratio=3451587.442, slack_mean_ratio=3451587.442
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [147] R67
    Average sensitivity: 0.107 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=20425183.058, slack_mean_ratio=20425183.058
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [148] R719
    Average sensitivity: 0.107 | Max sensitivity: 0.328 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=26.771, dual_mean=26.771, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [149] R131
    Average sensitivity: 0.107 | Max sensitivity: 0.369 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.142, dual_mean=0.142, binding=0.292, slack_max_ratio=0.296, slack_mean_ratio=0.296
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

  [150] R55
    Average sensitivity: 0.107 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 162,412.71
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=0.306, slack_mean_ratio=0.306
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250415', '20250402', '20250410', '20250401', '20250406']

============================================================
