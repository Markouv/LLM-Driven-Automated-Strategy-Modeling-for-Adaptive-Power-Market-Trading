
============================================================
Batch Attribution Analysis Report
============================================================

[Per-Period Objective Summary] (30 periods)
  20250601: objective_diff=-146,926.89, top_constraint=R167, worst_forecast=P_E_hat
  20250602: objective_diff=-154,820.95, top_constraint=R168, worst_forecast=P_E_hat
  20250603: objective_diff=-33,702.97, top_constraint=R171, worst_forecast=P_E_hat
  20250604: objective_diff=-133,585.77, top_constraint=R707, worst_forecast=P_E_hat
  20250605: objective_diff=-178,597.21, top_constraint=R168, worst_forecast=P_E_hat
  20250606: objective_diff=-89,403.62, top_constraint=R173, worst_forecast=P_E_hat
  20250607: objective_diff=-15,186.92, top_constraint=R171, worst_forecast=P_E_hat
  20250608: objective_diff=-81,778.20, top_constraint=R707, worst_forecast=P_E_hat
  20250609: objective_diff=-80,986.29, top_constraint=R707, worst_forecast=P_E_hat
  20250610: objective_diff=-170,525.64, top_constraint=R170, worst_forecast=P_E_hat
  20250611: objective_diff=-47,414.41, top_constraint=R167, worst_forecast=P_E_hat
  20250612: objective_diff=-128,573.61, top_constraint=R580, worst_forecast=P_E_hat
  20250613: objective_diff=-94,083.21, top_constraint=R173, worst_forecast=P_E_hat
  20250614: objective_diff=-200,651.13, top_constraint=R171, worst_forecast=P_E_hat
  20250615: objective_diff=-8,732.20, top_constraint=R171, worst_forecast=P_E_hat
  20250616: objective_diff=-38,640.89, top_constraint=R707, worst_forecast=P_E_hat
  20250617: objective_diff=-120,332.95, top_constraint=R71, worst_forecast=P_E_hat
  20250618: objective_diff=-253,695.75, top_constraint=R166, worst_forecast=P_E_hat
  20250619: objective_diff=-137,518.84, top_constraint=R707, worst_forecast=P_E_hat
  20250620: objective_diff=-182,038.69, top_constraint=R168, worst_forecast=P_E_hat
  20250621: objective_diff=-174,088.01, top_constraint=R169, worst_forecast=P_E_hat
  20250622: objective_diff=-249,280.79, top_constraint=R171, worst_forecast=P_E_hat
  20250623: objective_diff=-300,475.39, top_constraint=R169, worst_forecast=P_E_hat
  20250624: objective_diff=-136,112.64, top_constraint=R171, worst_forecast=P_E_hat
  20250625: objective_diff=-215,042.70, top_constraint=R171, worst_forecast=P_E_hat
  20250626: objective_diff=-102,624.16, top_constraint=R168, worst_forecast=P_E_hat
  20250627: objective_diff=-247,219.67, top_constraint=R164, worst_forecast=P_E_hat
  20250628: objective_diff=-169,721.34, top_constraint=R70, worst_forecast=P_E_hat
  20250629: objective_diff=-75,367.24, top_constraint=R168, worst_forecast=P_E_hat
  20250630: objective_diff=-251,453.72, top_constraint=R168, worst_forecast=P_E_hat

[Optimization Model Attribution Across Periods]

============================================================
Batch Attribution Summary
============================================================

[High-Frequency Sensitive Constraints Across Periods] (30 periods)

  R171:
    Frequency: 9/30 (30.0%)
    Average sensitivity: 0.760
    Average dual change: 572.39
    Cumulative active-set change: 9 intervals

  R173:
    Frequency: 7/30 (23.3%)
    Average sensitivity: 0.713
    Average dual change: 815.67
    Cumulative active-set change: 7 intervals

  R167:
    Frequency: 3/30 (10.0%)
    Average sensitivity: 0.736
    Average dual change: 335.26
    Cumulative active-set change: 3 intervals

  R169:
    Frequency: 3/30 (10.0%)
    Average sensitivity: 0.661
    Average dual change: 497.45
    Cumulative active-set change: 3 intervals

  R580:
    Frequency: 1/30 (3.3%)
    Average sensitivity: 0.430
    Average dual change: 17.59
    Cumulative active-set change: 1 intervals

[Objective Difference Statistics]
  Mean: -140619.39
  Standard deviation: 76786.50
  Max: -8732.20
  Min: -300475.39

[Batch Forecast Bias Summary]
  P_E_hat: avg_MAE=237.56, avg_RMSE=813.54, avg_MBE=+110.43, normal_ratio=0.00, heavy_tail_ratio=1.00, 

[Pooled Forecast-vs-Actual Statistical Analysis Across All Periods]

[Forecast Error Statistics]
  P_E_hat: MAE=237.56, bias=+110.43, MAPE=131.7%

[Forecast-vs-Actual Bias Statistical Analysis]
  Features analyzed: 1
  Worst feature by RMSE: P_E_hat (RMSE=927.74)
  Non-normal features: ['P_E_hat']
  Heavy-tail features: ['P_E_hat']
  Unreliable features: ['P_E_hat']
  Showing top 1 of 1 feature bias reports

  [Feature] P_E_hat
    Accuracy: MAE=237.56, RMSE=927.74, MAPE=131.69%, MBE=+110.43, R2=0.256
    Distribution: std=921.14, skew=+2.10, kurtosis=+28.44, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-45.33, P50=14.25, P95=562.99, heavy_tail=True (extreme_ratio=4.79%)
    Temporal: serial_corr=True, trend=改善 (-23.78)
    Conditional: high_vol_mape=0.00%, calm_mape=131.69%, direction_acc=91.88%
    Usability: INVALID | The forecast is invalid and the arbitrage logic cannot be trusted. | Recommended action: Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.

[Batch Summary Rows]

  Period: 20250601
    objective_pred: 160638
    objective_true: 13711.4
    objective_diff: -146927
    objective_diff_pct: -91.46
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R167
    top_sensitivity_score: 0.76
    total_binding_change: 105
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 156.39
    overall_diagnosis: Highly sensitive constraints: ['R167', 'R173']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-37.08) and is the main trigger of constraint sensitivity
    top1_constraint: R167
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 615.572
    top2_constraint: R173
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 1236.61
    top3_constraint: R168
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 548.956

  Period: 20250602
    objective_pred: 163313
    objective_true: 8492.21
    objective_diff: -154821
    objective_diff_pct: -94.8
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R168
    top_sensitivity_score: 0.4
    total_binding_change: 75
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 237.61
    overall_diagnosis: P_E_hat has the largest systematic bias (+232.98) and is the main trigger of constraint sensitivity
    top1_constraint: R168
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 1019.7
    top2_constraint: R707
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 2231.47
    top3_constraint: R708
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 2231.47

  Period: 20250603
    objective_pred: 46983
    objective_true: 13280.1
    objective_diff: -33703
    objective_diff_pct: -71.73
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R171
    top_sensitivity_score: 0.76
    total_binding_change: 71
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 56.98
    overall_diagnosis: Highly sensitive constraints: ['R171']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+37.59) and is the main trigger of constraint sensitivity
    top1_constraint: R171
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 300.058
    top2_constraint: R172
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 103.553
    top3_constraint: R707
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 293.973

  Period: 20250604
    objective_pred: 146159
    objective_true: 12573.7
    objective_diff: -133586
    objective_diff_pct: -91.4
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R707
    top_sensitivity_score: 0.4
    total_binding_change: 67
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 239.72
    overall_diagnosis: P_E_hat has the largest systematic bias (+236.58) and is the main trigger of constraint sensitivity
    top1_constraint: R707
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 1541.76
    top2_constraint: R708
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 2855.99
    top3_constraint: R709
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 2855.99

  Period: 20250605
    objective_pred: 197319
    objective_true: 18722.2
    objective_diff: -178597
    objective_diff_pct: -90.51
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R168
    top_sensitivity_score: 0.4
    total_binding_change: 73
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 298.3
    overall_diagnosis: P_E_hat has the largest systematic bias (+291.89) and is the main trigger of constraint sensitivity
    top1_constraint: R168
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 337.419
    top2_constraint: R707
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 1276.58
    top3_constraint: R708
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 3630.96

  Period: 20250606
    objective_pred: 97837.1
    objective_true: 8433.5
    objective_diff: -89403.6
    objective_diff_pct: -91.38
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R173
    top_sensitivity_score: 0.76
    total_binding_change: 83
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 95.02
    overall_diagnosis: Highly sensitive constraints: ['R173']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-4.00) and is the main trigger of constraint sensitivity
    top1_constraint: R173
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 876.811
    top2_constraint: R168
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 788.689
    top3_constraint: R175
    top3_sensitivity: 0.36507
    top3_binding_change: 1
    top3_dual_max_change: 1.2675

  Period: 20250607
    objective_pred: 22701.8
    objective_true: 7514.91
    objective_diff: -15186.9
    objective_diff_pct: -66.9
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R171
    top_sensitivity_score: 0.758
    total_binding_change: 62
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 36.91
    overall_diagnosis: Highly sensitive constraints: ['R171']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+27.99) and is the main trigger of constraint sensitivity
    top1_constraint: R171
    top1_sensitivity: 0.758439
    top1_binding_change: 1
    top1_dual_max_change: 99.6098
    top2_constraint: R166
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 108.697
    top3_constraint: R707
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 109.507

  Period: 20250608
    objective_pred: 91625.6
    objective_true: 9847.35
    objective_diff: -81778.2
    objective_diff_pct: -89.25
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R707
    top_sensitivity_score: 0.4
    total_binding_change: 68
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 157.16
    overall_diagnosis: P_E_hat has the largest systematic bias (+157.13) and is the main trigger of constraint sensitivity
    top1_constraint: R707
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 742.333
    top2_constraint: R708
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 742.333
    top3_constraint: R709
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 1819.28

  Period: 20250609
    objective_pred: 88480
    objective_true: 7493.76
    objective_diff: -80986.3
    objective_diff_pct: -91.53
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R707
    top_sensitivity_score: 0.4
    total_binding_change: 50
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 159.63
    overall_diagnosis: P_E_hat has the largest systematic bias (+151.94) and is the main trigger of constraint sensitivity
    top1_constraint: R707
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 1214.07
    top2_constraint: R708
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 1214.07
    top3_constraint: R709
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 1738.3

  Period: 20250610
    objective_pred: 187857
    objective_true: 17331.2
    objective_diff: -170526
    objective_diff_pct: -90.77
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R170
    top_sensitivity_score: 0.4
    total_binding_change: 53
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 309.21
    overall_diagnosis: P_E_hat has the largest systematic bias (+301.28) and is the main trigger of constraint sensitivity
    top1_constraint: R170
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 289.067
    top2_constraint: R707
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 1577.33
    top3_constraint: R708
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 3494.72

  Period: 20250611
    objective_pred: 385027
    objective_true: 337613
    objective_diff: -47414.4
    objective_diff_pct: -12.31
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R167
    top_sensitivity_score: 0.76
    total_binding_change: 68
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 434.04
    overall_diagnosis: Highly sensitive constraints: ['R167']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-25.83) and is the main trigger of constraint sensitivity
    top1_constraint: R167
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 308.322
    top2_constraint: R168
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 2813.7
    top3_constraint: R170
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 1096.63

  Period: 20250612
    objective_pred: 803972
    objective_true: 675398
    objective_diff: -128574
    objective_diff_pct: -15.99
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 2
    top_sensitive_constraint: R580
    top_sensitivity_score: 0.43
    total_binding_change: 64
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 405.96
    overall_diagnosis: P_E_hat has the largest systematic bias (+293.42) and is the main trigger of constraint sensitivity
    top1_constraint: R580
    top1_sensitivity: 0.430357
    top1_binding_change: 1
    top1_dual_max_change: 17.5892
    top2_constraint: R173
    top2_sensitivity: 0.430357
    top2_binding_change: -1
    top2_dual_max_change: 17.5892
    top3_constraint: R168
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 818.092

  Period: 20250613
    objective_pred: 114938
    objective_true: 20854.3
    objective_diff: -94083.2
    objective_diff_pct: -81.86
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R173
    top_sensitivity_score: 0.76
    total_binding_change: 64
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 113.25
    overall_diagnosis: Highly sensitive constraints: ['R173']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+66.96) and is the main trigger of constraint sensitivity
    top1_constraint: R173
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 369.975
    top2_constraint: R170
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 883.928
    top3_constraint: R707
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 294.658

  Period: 20250614
    objective_pred: 209272
    objective_true: 8621.06
    objective_diff: -200651
    objective_diff_pct: -95.88
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R171
    top_sensitivity_score: 0.76
    total_binding_change: 91
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 231.28
    overall_diagnosis: Highly sensitive constraints: ['R171', 'R173']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-211.44) and is the main trigger of constraint sensitivity
    top1_constraint: R171
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 366.84
    top2_constraint: R173
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 816.482
    top3_constraint: R168
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 219.379

  Period: 20250615
    objective_pred: 16402.7
    objective_true: 7670.46
    objective_diff: -8732.2
    objective_diff_pct: -53.24
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R171
    top_sensitivity_score: 0.76
    total_binding_change: 61
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 34.6
    overall_diagnosis: Highly sensitive constraints: ['R171']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-19.97) and is the main trigger of constraint sensitivity
    top1_constraint: R171
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 188.681
    top2_constraint: R167
    top2_sensitivity: 0.36943
    top2_binding_change: 1
    top2_dual_max_change: 2.3575
    top3_constraint: R550
    top3_sensitivity: 0.36943
    top3_binding_change: -1
    top3_dual_max_change: 2.3575

  Period: 20250616
    objective_pred: 51980.2
    objective_true: 13339.3
    objective_diff: -38640.9
    objective_diff_pct: -74.34
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R707
    top_sensitivity_score: 0.4
    total_binding_change: 61
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 88.12
    overall_diagnosis: P_E_hat has the largest systematic bias (+78.25) and is the main trigger of constraint sensitivity
    top1_constraint: R707
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 778.108
    top2_constraint: R708
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 778.108
    top3_constraint: R709
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 814.964

  Period: 20250617
    objective_pred: 137482
    objective_true: 17148.7
    objective_diff: -120333
    objective_diff_pct: -87.53
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R71
    top_sensitivity_score: 0.76
    total_binding_change: 71
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 214.28
    overall_diagnosis: Highly sensitive constraints: ['R71']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+206.16) and is the main trigger of constraint sensitivity
    top1_constraint: R71
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 827.928
    top2_constraint: R707
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 2632.22
    top3_constraint: R708
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 2632.22

  Period: 20250618
    objective_pred: 338386
    objective_true: 84690.2
    objective_diff: -253696
    objective_diff_pct: -74.97
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R166
    top_sensitivity_score: 0.4
    total_binding_change: 85
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 458.39
    overall_diagnosis: P_E_hat has the largest systematic bias (+450.39) and is the main trigger of constraint sensitivity
    top1_constraint: R166
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 100.273
    top2_constraint: R168
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 212.471
    top3_constraint: R707
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 2440.29

  Period: 20250619
    objective_pred: 153726
    objective_true: 16207.4
    objective_diff: -137519
    objective_diff_pct: -89.46
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R707
    top_sensitivity_score: 0.4
    total_binding_change: 54
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 243.02
    overall_diagnosis: P_E_hat has the largest systematic bias (+237.67) and is the main trigger of constraint sensitivity
    top1_constraint: R707
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 1379.72
    top2_constraint: R708
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 2976.71
    top3_constraint: R709
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 2976.71

  Period: 20250620
    objective_pred: 195428
    objective_true: 13389.7
    objective_diff: -182039
    objective_diff_pct: -93.15
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R168
    top_sensitivity_score: 0.4
    total_binding_change: 55
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 293.76
    overall_diagnosis: P_E_hat has the largest systematic bias (+290.15) and is the main trigger of constraint sensitivity
    top1_constraint: R168
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 427.331
    top2_constraint: R707
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 1054.95
    top3_constraint: R708
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 3566.63

  Period: 20250621
    objective_pred: 181781
    objective_true: 7693.14
    objective_diff: -174088
    objective_diff_pct: -95.77
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R169
    top_sensitivity_score: 0.76
    total_binding_change: 75
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 198.73
    overall_diagnosis: Highly sensitive constraints: ['R169', 'R171']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-180.58) and is the main trigger of constraint sensitivity
    top1_constraint: R169
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 409.137
    top2_constraint: R171
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 696.751
    top3_constraint: R168
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 166.339

  Period: 20250622
    objective_pred: 255539
    objective_true: 6258.14
    objective_diff: -249281
    objective_diff_pct: -97.55
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: R171
    top_sensitivity_score: 0.76
    total_binding_change: 80
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 279.34
    overall_diagnosis: Highly sensitive constraints: ['R171']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-264.13) and is the main trigger of constraint sensitivity
    top1_constraint: R171
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 451.186
    top2_constraint: R169
    top2_sensitivity: 0.462039
    top2_binding_change: 1
    top2_dual_max_change: 25.5098
    top3_constraint: R168
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 334.553

  Period: 20250623
    objective_pred: 308319
    objective_true: 7843.37
    objective_diff: -300475
    objective_diff_pct: -97.46
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R169
    top_sensitivity_score: 0.76
    total_binding_change: 102
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 333.69
    overall_diagnosis: Highly sensitive constraints: ['R169', 'R171']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-309.20) and is the main trigger of constraint sensitivity
    top1_constraint: R169
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 1057.7
    top2_constraint: R171
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 799.918
    top3_constraint: R168
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 292.386

  Period: 20250624
    objective_pred: 141859
    objective_true: 5746.35
    objective_diff: -136113
    objective_diff_pct: -95.95
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R171
    top_sensitivity_score: 0.76
    total_binding_change: 102
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 156.33
    overall_diagnosis: Highly sensitive constraints: ['R171', 'R173']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-135.32) and is the main trigger of constraint sensitivity
    top1_constraint: R171
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 237.269
    top2_constraint: R173
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 284.467
    top3_constraint: R168
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 163.934

  Period: 20250625
    objective_pred: 224103
    objective_true: 9060.46
    objective_diff: -215043
    objective_diff_pct: -95.96
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: R171
    top_sensitivity_score: 0.76
    total_binding_change: 120
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 222.7
    overall_diagnosis: Highly sensitive constraints: ['R171', 'R173']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-191.70) and is the main trigger of constraint sensitivity
    top1_constraint: R171
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 2011.18
    top2_constraint: R173
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 2107.76
    top3_constraint: R167
    top3_sensitivity: 0.687572
    top3_binding_change: 1
    top3_dual_max_change: 81.893

  Period: 20250626
    objective_pred: 704986
    objective_true: 602362
    objective_diff: -102624
    objective_diff_pct: -14.56
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R168
    top_sensitivity_score: 0.4
    total_binding_change: 47
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 398.09
    overall_diagnosis: P_E_hat has the largest systematic bias (+382.28) and is the main trigger of constraint sensitivity
    top1_constraint: R168
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 142.099
    top2_constraint: R178
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 195.819
    top3_constraint: R70
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 871.869

  Period: 20250627
    objective_pred: 322955
    objective_true: 75735.5
    objective_diff: -247220
    objective_diff_pct: -76.55
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R164
    top_sensitivity_score: 0.4
    total_binding_change: 84
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 502.1
    overall_diagnosis: P_E_hat has the largest systematic bias (+488.61) and is the main trigger of constraint sensitivity
    top1_constraint: R164
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 605.349
    top2_constraint: R706
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 1358.03
    top3_constraint: R707
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 2550.74

  Period: 20250628
    objective_pred: 182811
    objective_true: 13090.1
    objective_diff: -169721
    objective_diff_pct: -92.84
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R70
    top_sensitivity_score: 0.76
    total_binding_change: 72
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 263.45
    overall_diagnosis: Highly sensitive constraints: ['R70']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+262.30) and is the main trigger of constraint sensitivity
    top1_constraint: R70
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 416.812
    top2_constraint: R168
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 1047.72
    top3_constraint: R707
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 390.757

  Period: 20250629
    objective_pred: 88929.6
    objective_true: 13562.3
    objective_diff: -75367.2
    objective_diff_pct: -84.75
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R168
    top_sensitivity_score: 0.4
    total_binding_change: 52
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 101.28
    overall_diagnosis: P_E_hat has the largest systematic bias (+93.40) and is the main trigger of constraint sensitivity
    top1_constraint: R168
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 976.505
    top2_constraint: R707
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 501.959
    top3_constraint: R708
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 501.959

  Period: 20250630
    objective_pred: 274153
    objective_true: 22698.9
    objective_diff: -251454
    objective_diff_pct: -91.72
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R168
    top_sensitivity_score: 0.4
    total_binding_change: 35
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 407.41
    overall_diagnosis: P_E_hat has the largest systematic bias (+405.00) and is the main trigger of constraint sensitivity
    top1_constraint: R168
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 284.956
    top2_constraint: R707
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 5270.3
    top3_constraint: R708
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 5270.3

[Detailed Attribution Reports for Top 6 Objective-Impact Periods]

------------------------------------------------------------
Detailed Attribution Report for Period 20250623 (|objective_diff|=300,475.39)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 308,318.76
  Actual scenario: 7,843.37
  Difference: -300,475.39 (-97.5%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R169
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=1057.70, mean=1057.70
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: Maximum dual change is 1057.7, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [2] R171
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=799.92, mean=799.92
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: Maximum dual change is 799.9, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [3] R168
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=292.39, mean=292.39
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 292.4, indicating that forecast error materially changed the marginal value of this constraint

  [4] R170
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=317.78, mean=317.78
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 317.8, indicating that forecast error materially changed the marginal value of this constraint

  [5] R172
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=318.21, mean=318.21
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 318.2, indicating that forecast error materially changed the marginal value of this constraint

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 5.48
    Dominant constraint: R169 (contribution 0.0%)

  P_c:
    Maximum change: 50.00, mean change: 6.75
    Dominant constraint: R169 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 1.57
    Dominant constraint: R169 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.33
    Dominant constraint: R708 (contribution 23.4%)

  E:
    Maximum change: 44.99, mean change: 12.82
    Dominant constraint: R169 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 122 of 122 suggestions

  🔴 [HIGH] R169 (sensitivity=0.760)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 1057.7, mean dual change is 1057.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of R169 moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to R169 in the objective to reduce sensitivity to forecast error

  🔴 [HIGH] R171 (sensitivity=0.760)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 799.9, mean dual change is 799.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of R171 moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to R171 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R168 (sensitivity=0.400)
    Evidence: Maximum dual change is 292.4, mean dual change is 292.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R168 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R170 (sensitivity=0.400)
    Evidence: Maximum dual change is 317.8, mean dual change is 317.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R170 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R172 (sensitivity=0.400)
    Evidence: Maximum dual change is 318.2, mean dual change is 318.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R172 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R707 (sensitivity=0.400)
    Evidence: Maximum dual change is 684.3, mean dual change is 684.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R707 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R708 (sensitivity=0.400)
    Evidence: Maximum dual change is 3673.4, mean dual change is 3673.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R708 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R709 (sensitivity=0.400)
    Evidence: Maximum dual change is 3673.4, mean dual change is 3673.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R709 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R710 (sensitivity=0.400)
    Evidence: Maximum dual change is 3673.4, mean dual change is 3673.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R710 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R470 (sensitivity=0.369)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R470 moderately to leave buffer against forecast error

  🟢 [LOW] R468 (sensitivity=0.367)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R468 moderately to leave buffer against forecast error

  🟢 [LOW] R467 (sensitivity=0.365)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R467 moderately to leave buffer against forecast error

  🟢 [LOW] R560 (sensitivity=0.365)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R560 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R173 (sensitivity=0.364)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R173 moderately to leave buffer against forecast error

  🟢 [LOW] R580 (sensitivity=0.364)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R580 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R159 (sensitivity=0.364)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R159 moderately to leave buffer against forecast error

  🟢 [LOW] R510 (sensitivity=0.364)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R510 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R418 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R418 moderately to leave buffer against forecast error

  🟢 [LOW] R141 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R141 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R115 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R115 moderately to leave buffer against forecast error

  🟢 [LOW] R290 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R290 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R508 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R508 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R507 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R507 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R288 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R288 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R287 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R287 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R570 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R570 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R509 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R509 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R578 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R578 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R558 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R558 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R568 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R568 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R559 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R559 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R557 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R557 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R562 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R562 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R572 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R572 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R417 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R417 moderately to leave buffer against forecast error

  🟢 [LOW] R567 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R567 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R419 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R419 moderately to leave buffer against forecast error

  🟢 [LOW] R113 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R113 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R289 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R289 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R279 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R279 moderately to leave buffer against forecast error

  🟢 [LOW] R577 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R577 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R579 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R579 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R459 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R459 moderately to leave buffer against forecast error

  🟢 [LOW] R569 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R569 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R153 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R153 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R481 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R481 moderately to leave buffer against forecast error

  🟢 [LOW] R167 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R167 moderately to leave buffer against forecast error

  🟢 [LOW] R511 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R511 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R551 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R551 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R0 moderately to leave buffer against forecast error

  🟢 [LOW] R19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R19 moderately to leave buffer against forecast error

  🟢 [LOW] R26 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R26 moderately to leave buffer against forecast error

  🟢 [LOW] R281 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R281 moderately to leave buffer against forecast error

  🟢 [LOW] R29 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R29 moderately to leave buffer against forecast error

  🟢 [LOW] R33 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R33 moderately to leave buffer against forecast error

  🟢 [LOW] R391 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R391 moderately to leave buffer against forecast error

  🟢 [LOW] R47 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R47 moderately to leave buffer against forecast error

  🟢 [LOW] R51 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R51 moderately to leave buffer against forecast error

  🟢 [LOW] R521 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R521 moderately to leave buffer against forecast error

  🟢 [LOW] R533 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R533 moderately to leave buffer against forecast error

  🟢 [LOW] R534 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R534 moderately to leave buffer against forecast error

  🟢 [LOW] R535 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R535 moderately to leave buffer against forecast error

  🟢 [LOW] R536 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R536 moderately to leave buffer against forecast error

  🟢 [LOW] R545 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R545 moderately to leave buffer against forecast error

  🟢 [LOW] R565 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R565 moderately to leave buffer against forecast error

  🟢 [LOW] R575 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R575 moderately to leave buffer against forecast error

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

  🟢 [LOW] R611 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R611 moderately to leave buffer against forecast error

  🟢 [LOW] R621 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R621 moderately to leave buffer against forecast error

  🟢 [LOW] R63 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R63 moderately to leave buffer against forecast error

  🟢 [LOW] R631 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R631 moderately to leave buffer against forecast error

  🟢 [LOW] R641 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R641 moderately to leave buffer against forecast error

  🟢 [LOW] R67 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R67 moderately to leave buffer against forecast error

  🟢 [LOW] R69 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R69 moderately to leave buffer against forecast error

  🟢 [LOW] R70 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R70 moderately to leave buffer against forecast error

  🟢 [LOW] R75 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R75 moderately to leave buffer against forecast error

  🟢 [LOW] R76 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R76 moderately to leave buffer against forecast error

  🟢 [LOW] R79 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R79 moderately to leave buffer against forecast error

  🟢 [LOW] R81 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R81 moderately to leave buffer against forecast error

  🟢 [LOW] R85 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R85 moderately to leave buffer against forecast error

  🟢 [LOW] R91 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R91 moderately to leave buffer against forecast error

  🟢 [LOW] R94 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R94 moderately to leave buffer against forecast error

  🟢 [LOW] R1 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R1 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R27 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R27 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R28 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R28 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R46 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R46 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R50 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R50 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R542 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R542 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R552 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R552 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R553 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R553 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R554 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R554 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R556 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R556 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R561 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R561 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R571 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R571 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R78 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R78 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R90 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R90 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R95 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R95 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R71 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R71 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R66 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R66 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R55 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R55 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R581 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R581 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R77 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R77 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R84 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R84 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R32 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R32 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R411 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R411 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R441 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R441 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R706 (sensitivity=0.337)
    Evidence: Maximum dual change is 84.3, mean dual change is 84.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R706 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R705 (sensitivity=0.302)
    Evidence: Maximum dual change is 75.5, mean dual change is 75.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R705 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R353 (sensitivity=0.300)

  🟢 [LOW] R354 (sensitivity=0.300)

  🟢 [LOW] R355 (sensitivity=0.300)

  🟢 [LOW] R356 (sensitivity=0.300)

  🟢 [LOW] R421 (sensitivity=0.300)

  🟢 [LOW] R469 (sensitivity=0.300)

  🟢 [LOW] R471 (sensitivity=0.300)

  🟢 [LOW] R613 (sensitivity=0.300)

  🟢 [LOW] R614 (sensitivity=0.300)

  🟢 [LOW] R615 (sensitivity=0.300)

  🟢 [LOW] R616 (sensitivity=0.300)

[Overall Diagnosis]
  Highly sensitive constraints: ['R169', 'R171']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-309.20) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250618 (|objective_diff|=253,695.75)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 338,385.92
  Actual scenario: 84,690.17
  Difference: -253,695.75 (-75.0%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R166
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=100.27, mean=100.27
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 100.3, indicating that forecast error materially changed the marginal value of this constraint

  [2] R168
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=212.47, mean=212.47
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 212.5, indicating that forecast error materially changed the marginal value of this constraint

  [3] R707
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=2440.29, mean=2440.29
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 2440.3, indicating that forecast error materially changed the marginal value of this constraint

  [4] R708
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=5588.74, mean=5588.74
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 5588.7, indicating that forecast error materially changed the marginal value of this constraint

  [5] R709
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=5797.51, mean=5797.51
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 5797.5, indicating that forecast error materially changed the marginal value of this constraint

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 4.53
    Dominant constraint: R166 (contribution 0.0%)

  P_c:
    Maximum change: 50.00, mean change: 6.81
    Dominant constraint: R166 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 0.99
    Dominant constraint: R166 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.21
    Dominant constraint: R709 (contribution 26.7%)

  E:
    Maximum change: 39.20, mean change: 7.91
    Dominant constraint: R166 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 109 of 109 suggestions

  🟢 [LOW] R166 (sensitivity=0.400)
    Evidence: Maximum dual change is 100.3, mean dual change is 100.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R166 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R168 (sensitivity=0.400)
    Evidence: Maximum dual change is 212.5, mean dual change is 212.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R168 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R707 (sensitivity=0.400)
    Evidence: Maximum dual change is 2440.3, mean dual change is 2440.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R707 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R708 (sensitivity=0.400)
    Evidence: Maximum dual change is 5588.7, mean dual change is 5588.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R708 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R709 (sensitivity=0.400)
    Evidence: Maximum dual change is 5797.5, mean dual change is 5797.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R709 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R710 (sensitivity=0.400)
    Evidence: Maximum dual change is 5249.2, mean dual change is 5249.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R710 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R711 (sensitivity=0.400)
    Evidence: Maximum dual change is 540.6, mean dual change is 540.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R711 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R712 (sensitivity=0.400)
    Evidence: Maximum dual change is 432.8, mean dual change is 432.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R712 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R590 (sensitivity=0.364)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R590 moderately to leave buffer against forecast error

  🟢 [LOW] R175 (sensitivity=0.364)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R175 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R157 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R157 moderately to leave buffer against forecast error

  🟢 [LOW] R101 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R101 moderately to leave buffer against forecast error

  🟢 [LOW] R153 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R153 moderately to leave buffer against forecast error

  🟢 [LOW] R480 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R480 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R440 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R440 moderately to leave buffer against forecast error

  🟢 [LOW] R145 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R145 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R498 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R498 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R109 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R109 moderately to leave buffer against forecast error

  🟢 [LOW] R499 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R499 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R438 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R438 moderately to leave buffer against forecast error

  🟢 [LOW] R588 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R588 moderately to leave buffer against forecast error

  🟢 [LOW] R589 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R589 moderately to leave buffer against forecast error

  🟢 [LOW] R478 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R478 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R257 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R257 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R238 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R238 moderately to leave buffer against forecast error

  🟢 [LOW] R105 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R105 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R218 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R218 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R240 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R240 moderately to leave buffer against forecast error

  🟢 [LOW] R439 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R439 moderately to leave buffer against forecast error

  🟢 [LOW] R259 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R259 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R497 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R497 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R479 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R479 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R139 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R139 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R437 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R437 moderately to leave buffer against forecast error

  🟢 [LOW] R409 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R409 moderately to leave buffer against forecast error

  🟢 [LOW] R410 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R410 moderately to leave buffer against forecast error

  🟢 [LOW] R237 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R237 moderately to leave buffer against forecast error

  🟢 [LOW] R449 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R449 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R111 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R111 moderately to leave buffer against forecast error

  🟢 [LOW] R269 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R269 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R407 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R407 moderately to leave buffer against forecast error

  🟢 [LOW] R477 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R477 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R217 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R217 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R219 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R219 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R239 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R239 moderately to leave buffer against forecast error

  🟢 [LOW] R1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R1 moderately to leave buffer against forecast error

  🟢 [LOW] R241 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R241 moderately to leave buffer against forecast error

  🟢 [LOW] R28 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R28 moderately to leave buffer against forecast error

  🟢 [LOW] R281 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R281 moderately to leave buffer against forecast error

  🟢 [LOW] R33 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R33 moderately to leave buffer against forecast error

  🟢 [LOW] R35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R35 moderately to leave buffer against forecast error

  🟢 [LOW] R371 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R371 moderately to leave buffer against forecast error

  🟢 [LOW] R47 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R47 moderately to leave buffer against forecast error

  🟢 [LOW] R53 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R53 moderately to leave buffer against forecast error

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

  🟢 [LOW] R567 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R567 moderately to leave buffer against forecast error

  🟢 [LOW] R57 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R57 moderately to leave buffer against forecast error

  🟢 [LOW] R571 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R571 moderately to leave buffer against forecast error

  🟢 [LOW] R58 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R58 moderately to leave buffer against forecast error

  🟢 [LOW] R72 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R72 moderately to leave buffer against forecast error

  🟢 [LOW] R75 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R75 moderately to leave buffer against forecast error

  🟢 [LOW] R0 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R0 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R29 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R29 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R34 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R34 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R46 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R46 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R52 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R52 to prevent forecast error from causing the constraint to be overlooked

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

  🟢 [LOW] R9 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R9 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R49 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R49 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R71 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R71 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R79 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R79 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R81 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R81 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R32 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R32 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R74 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R74 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R471 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R471 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R607 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R607 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R611 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R611 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R331 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R331 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R391 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R391 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R551 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R551 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R597 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R597 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R601 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R601 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R151 (sensitivity=0.300)

  🟢 [LOW] R353 (sensitivity=0.300)

  🟢 [LOW] R354 (sensitivity=0.300)

  🟢 [LOW] R355 (sensitivity=0.300)

  🟢 [LOW] R356 (sensitivity=0.300)

  🟢 [LOW] R411 (sensitivity=0.300)

  🟢 [LOW] R421 (sensitivity=0.300)

  🟢 [LOW] R441 (sensitivity=0.300)

  🟢 [LOW] R563 (sensitivity=0.300)

  🟢 [LOW] R564 (sensitivity=0.300)

  🟢 [LOW] R565 (sensitivity=0.300)

  🟢 [LOW] R566 (sensitivity=0.300)

  🟢 [LOW] R577 (sensitivity=0.300)

  🟢 [LOW] R581 (sensitivity=0.300)

  🟢 [LOW] R587 (sensitivity=0.300)

  🟢 [LOW] R591 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (+450.39) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250630 (|objective_diff|=251,453.72)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 274,152.67
  Actual scenario: 22,698.94
  Difference: -251,453.72 (-91.7%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R168
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=284.96, mean=284.96
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 285.0, indicating that forecast error materially changed the marginal value of this constraint

  [2] R707
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=5270.30, mean=5270.30
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 5270.3, indicating that forecast error materially changed the marginal value of this constraint

  [3] R708
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=5270.30, mean=5270.30
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 5270.3, indicating that forecast error materially changed the marginal value of this constraint

  [4] R709
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=5270.30, mean=5270.30
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 5270.3, indicating that forecast error materially changed the marginal value of this constraint

  [5] R71
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=1569.80, mean=1569.80
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 1569.8, indicating that forecast error materially changed the marginal value of this constraint

[Decision Change Attribution]

  P_d:
    Maximum change: 33.69, mean change: 2.08
    Dominant constraint: R168 (contribution 0.0%)

  P_c:
    Maximum change: 45.95, mean change: 1.92
    Dominant constraint: R168 (contribution 0.0%)

  A:
    Maximum change: 33.69, mean change: 0.24
    Dominant constraint: R168 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.04
    Dominant constraint: R168 (contribution 0.0%)

  E:
    Maximum change: 21.37, mean change: 1.83
    Dominant constraint: R168 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 48 of 48 suggestions

  🟢 [LOW] R168 (sensitivity=0.400)
    Evidence: Maximum dual change is 285.0, mean dual change is 285.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R168 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R707 (sensitivity=0.400)
    Evidence: Maximum dual change is 5270.3, mean dual change is 5270.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R707 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R708 (sensitivity=0.400)
    Evidence: Maximum dual change is 5270.3, mean dual change is 5270.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R708 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R709 (sensitivity=0.400)
    Evidence: Maximum dual change is 5270.3, mean dual change is 5270.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R709 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R71 (sensitivity=0.400)
    Evidence: Maximum dual change is 1569.8, mean dual change is 1569.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R71 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R710 (sensitivity=0.400)
    Evidence: Maximum dual change is 4325.5, mean dual change is 4325.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R710 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R711 (sensitivity=0.400)
    Evidence: Maximum dual change is 443.4, mean dual change is 443.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R711 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R712 (sensitivity=0.400)
    Evidence: Maximum dual change is 177.1, mean dual change is 177.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R712 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R113 (sensitivity=0.364)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R113 moderately to leave buffer against forecast error

  🟢 [LOW] R280 (sensitivity=0.364)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R280 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R166 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R166 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R260 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R260 moderately to leave buffer against forecast error

  🟢 [LOW] R109 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R109 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R278 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R278 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R279 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R279 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R258 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R258 moderately to leave buffer against forecast error

  🟢 [LOW] R277 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R277 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R257 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R257 moderately to leave buffer against forecast error

  🟢 [LOW] R259 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R259 moderately to leave buffer against forecast error

  🟢 [LOW] R17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R17 moderately to leave buffer against forecast error

  🟢 [LOW] R32 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R32 moderately to leave buffer against forecast error

  🟢 [LOW] R353 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R353 moderately to leave buffer against forecast error

  🟢 [LOW] R354 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R354 moderately to leave buffer against forecast error

  🟢 [LOW] R355 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R355 moderately to leave buffer against forecast error

  🟢 [LOW] R356 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R356 moderately to leave buffer against forecast error

  🟢 [LOW] R371 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R371 moderately to leave buffer against forecast error

  🟢 [LOW] R441 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R441 moderately to leave buffer against forecast error

  🟢 [LOW] R75 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R75 moderately to leave buffer against forecast error

  🟢 [LOW] R78 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R78 moderately to leave buffer against forecast error

  🟢 [LOW] R542 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R542 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R79 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R79 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R13 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R13 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R30 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R30 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R343 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R343 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R344 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R344 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R345 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R345 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R346 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R346 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R74 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R74 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R541 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R541 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R581 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R581 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R591 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R591 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R601 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R601 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R611 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R611 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R261 (sensitivity=0.300)

  🟢 [LOW] R563 (sensitivity=0.300)

  🟢 [LOW] R564 (sensitivity=0.300)

  🟢 [LOW] R565 (sensitivity=0.300)

  🟢 [LOW] R566 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (+405.00) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250622 (|objective_diff|=249,280.79)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 255,538.93
  Actual scenario: 6,258.14
  Difference: -249,280.79 (-97.5%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R171
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=451.19, mean=451.19
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: Maximum dual change is 451.2, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [2] R169
      Sensitivity score: 0.462 | Priority: MEDIUM
      Dual change: max=25.51, mean=25.51
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [3] R168
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=334.55, mean=334.55
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 334.6, indicating that forecast error materially changed the marginal value of this constraint

  [4] R170
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=343.24, mean=343.24
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 343.2, indicating that forecast error materially changed the marginal value of this constraint

  [5] R172
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=345.68, mean=345.68
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 345.7, indicating that forecast error materially changed the marginal value of this constraint

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 4.52
    Dominant constraint: R171 (contribution 0.0%)

  P_c:
    Maximum change: 50.00, mean change: 4.30
    Dominant constraint: R171 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 1.56
    Dominant constraint: R171 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.27
    Dominant constraint: R171 (contribution 0.0%)

  E:
    Maximum change: 44.99, mean change: 10.74
    Dominant constraint: R171 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 95 of 95 suggestions

  🔴 [HIGH] R171 (sensitivity=0.760)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 451.2, mean dual change is 451.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of R171 moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to R171 in the objective to reduce sensitivity to forecast error

  🟡 [MEDIUM] R169 (sensitivity=0.462)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R169 moderately to leave buffer against forecast error

  🟢 [LOW] R168 (sensitivity=0.400)
    Evidence: Maximum dual change is 334.6, mean dual change is 334.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R168 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R170 (sensitivity=0.400)
    Evidence: Maximum dual change is 343.2, mean dual change is 343.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R170 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R172 (sensitivity=0.400)
    Evidence: Maximum dual change is 345.7, mean dual change is 345.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R172 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R707 (sensitivity=0.400)
    Evidence: Maximum dual change is 182.0, mean dual change is 182.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R707 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R708 (sensitivity=0.400)
    Evidence: Maximum dual change is 3953.0, mean dual change is 3953.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R708 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R709 (sensitivity=0.400)
    Evidence: Maximum dual change is 3953.0, mean dual change is 3953.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R709 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R710 (sensitivity=0.400)
    Evidence: Maximum dual change is 3953.0, mean dual change is 3953.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R710 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R570 (sensitivity=0.366)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R570 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R133 (sensitivity=0.365)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R133 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R560 (sensitivity=0.364)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R560 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R135 (sensitivity=0.364)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R135 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R173 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R173 moderately to leave buffer against forecast error

  🟢 [LOW] R580 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R580 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R147 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R147 moderately to leave buffer against forecast error

  🟢 [LOW] R450 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R450 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R558 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R558 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R388 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R388 moderately to leave buffer against forecast error

  🟢 [LOW] R568 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R568 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R378 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R378 moderately to leave buffer against forecast error

  🟢 [LOW] R578 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R578 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R387 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R387 moderately to leave buffer against forecast error

  🟢 [LOW] R377 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R377 moderately to leave buffer against forecast error

  🟢 [LOW] R389 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R389 moderately to leave buffer against forecast error

  🟢 [LOW] R512 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R512 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R557 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R557 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R447 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R447 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R379 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R379 moderately to leave buffer against forecast error

  🟢 [LOW] R559 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R559 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R569 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R569 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R567 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R567 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R577 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R577 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R579 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R579 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R449 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R449 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R472 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R472 moderately to leave buffer against forecast error

  🟢 [LOW] R152 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R152 moderately to leave buffer against forecast error

  🟢 [LOW] R16 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R16 moderately to leave buffer against forecast error

  🟢 [LOW] R24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R24 moderately to leave buffer against forecast error

  🟢 [LOW] R26 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R26 moderately to leave buffer against forecast error

  🟢 [LOW] R31 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R31 moderately to leave buffer against forecast error

  🟢 [LOW] R47 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R47 moderately to leave buffer against forecast error

  🟢 [LOW] R515 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R515 moderately to leave buffer against forecast error

  🟢 [LOW] R521 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R521 moderately to leave buffer against forecast error

  🟢 [LOW] R533 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R533 moderately to leave buffer against forecast error

  🟢 [LOW] R534 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R534 moderately to leave buffer against forecast error

  🟢 [LOW] R535 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R535 moderately to leave buffer against forecast error

  🟢 [LOW] R536 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R536 moderately to leave buffer against forecast error

  🟢 [LOW] R545 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R545 moderately to leave buffer against forecast error

  🟢 [LOW] R565 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R565 moderately to leave buffer against forecast error

  🟢 [LOW] R575 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R575 moderately to leave buffer against forecast error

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

  🟢 [LOW] R631 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R631 moderately to leave buffer against forecast error

  🟢 [LOW] R641 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R641 moderately to leave buffer against forecast error

  🟢 [LOW] R69 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R69 moderately to leave buffer against forecast error

  🟢 [LOW] R70 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R70 moderately to leave buffer against forecast error

  🟢 [LOW] R74 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R74 moderately to leave buffer against forecast error

  🟢 [LOW] R76 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R76 moderately to leave buffer against forecast error

  🟢 [LOW] R81 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R81 moderately to leave buffer against forecast error

  🟢 [LOW] R83 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R83 moderately to leave buffer against forecast error

  🟢 [LOW] R85 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R85 moderately to leave buffer against forecast error

  🟢 [LOW] R90 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R90 moderately to leave buffer against forecast error

  🟢 [LOW] R17 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R17 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R25 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R25 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R27 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R27 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R30 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R30 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R542 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R542 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R552 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R552 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R553 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R553 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R554 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R554 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R556 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R556 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R561 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R561 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R562 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R562 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R571 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R571 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R572 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R572 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R84 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R84 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R91 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R91 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R71 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R71 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R581 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R581 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R77 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R77 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R451 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R451 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R82 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R82 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R551 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R551 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R421 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R421 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R706 (sensitivity=0.329)
    Evidence: Maximum dual change is 82.3, mean dual change is 82.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R706 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R167 (sensitivity=0.300)

  🟢 [LOW] R381 (sensitivity=0.300)

  🟢 [LOW] R391 (sensitivity=0.300)

  🟢 [LOW] R603 (sensitivity=0.300)

  🟢 [LOW] R604 (sensitivity=0.300)

  🟢 [LOW] R605 (sensitivity=0.300)

  🟢 [LOW] R606 (sensitivity=0.300)

[Overall Diagnosis]
  Highly sensitive constraints: ['R171']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-264.13) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250627 (|objective_diff|=247,219.67)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 322,955.13
  Actual scenario: 75,735.46
  Difference: -247,219.67 (-76.5%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R164
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=605.35, mean=605.35
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 605.3, indicating that forecast error materially changed the marginal value of this constraint

  [2] R706
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=1358.03, mean=1358.03
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 1358.0, indicating that forecast error materially changed the marginal value of this constraint

  [3] R707
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=2550.74, mean=2550.74
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 2550.7, indicating that forecast error materially changed the marginal value of this constraint

  [4] R708
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=6197.20, mean=6197.20
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 6197.2, indicating that forecast error materially changed the marginal value of this constraint

  [5] R709
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=6484.58, mean=6484.58
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 6484.6, indicating that forecast error materially changed the marginal value of this constraint

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 7.12
    Dominant constraint: R709 (contribution 28.5%)

  P_c:
    Maximum change: 47.03, mean change: 4.97
    Dominant constraint: R164 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 1.22
    Dominant constraint: R709 (contribution 28.5%)

  u:
    Maximum change: 1.00, mean change: 0.21
    Dominant constraint: R709 (contribution 28.5%)

  E:
    Maximum change: 45.00, mean change: 7.28
    Dominant constraint: R709 (contribution 28.5%)

[Improvement Suggestions]
  Showing top 107 of 107 suggestions

  🟢 [LOW] R164 (sensitivity=0.400)
    Evidence: Maximum dual change is 605.3, mean dual change is 605.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R164 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R706 (sensitivity=0.400)
    Evidence: Maximum dual change is 1358.0, mean dual change is 1358.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R706 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R707 (sensitivity=0.400)
    Evidence: Maximum dual change is 2550.7, mean dual change is 2550.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R707 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R708 (sensitivity=0.400)
    Evidence: Maximum dual change is 6197.2, mean dual change is 6197.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R708 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R709 (sensitivity=0.400)
    Evidence: Maximum dual change is 6484.6, mean dual change is 6484.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R709 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R710 (sensitivity=0.400)
    Evidence: Maximum dual change is 2130.4, mean dual change is 2130.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R710 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R711 (sensitivity=0.400)
    Evidence: Maximum dual change is 329.8, mean dual change is 329.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R711 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R712 (sensitivity=0.400)
    Evidence: Maximum dual change is 203.4, mean dual change is 203.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R712 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R713 (sensitivity=0.400)
    Evidence: Maximum dual change is 137.8, mean dual change is 137.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R713 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R714 (sensitivity=0.400)
    Evidence: Maximum dual change is 122.8, mean dual change is 122.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R714 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R76 (sensitivity=0.400)
    Evidence: Maximum dual change is 1442.5, mean dual change is 1442.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R76 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R109 (sensitivity=0.365)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R109 moderately to leave buffer against forecast error

  🟢 [LOW] R260 (sensitivity=0.365)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R260 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R240 (sensitivity=0.364)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R240 moderately to leave buffer against forecast error

  🟢 [LOW] R105 (sensitivity=0.364)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R105 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R151 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R151 moderately to leave buffer against forecast error

  🟢 [LOW] R410 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R410 moderately to leave buffer against forecast error

  🟢 [LOW] R139 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R139 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R159 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R159 moderately to leave buffer against forecast error

  🟢 [LOW] R572 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R572 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R137 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R137 moderately to leave buffer against forecast error

  🟢 [LOW] R468 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R468 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R408 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R408 moderately to leave buffer against forecast error

  🟢 [LOW] R509 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R509 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R258 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R258 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R467 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R467 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R238 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R238 moderately to leave buffer against forecast error

  🟢 [LOW] R257 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R257 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R507 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R507 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R508 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R508 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R237 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R237 moderately to leave buffer against forecast error

  🟢 [LOW] R409 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R409 moderately to leave buffer against forecast error

  🟢 [LOW] R469 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R469 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R259 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R259 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R239 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R239 moderately to leave buffer against forecast error

  🟢 [LOW] R407 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R407 moderately to leave buffer against forecast error

  🟢 [LOW] R399 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R399 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R582 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R582 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R397 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R397 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R480 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R480 moderately to leave buffer against forecast error

  🟢 [LOW] R1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R1 moderately to leave buffer against forecast error

  🟢 [LOW] R17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R17 moderately to leave buffer against forecast error

  🟢 [LOW] R231 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R231 moderately to leave buffer against forecast error

  🟢 [LOW] R26 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R26 moderately to leave buffer against forecast error

  🟢 [LOW] R28 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R28 moderately to leave buffer against forecast error

  🟢 [LOW] R291 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R291 moderately to leave buffer against forecast error

  🟢 [LOW] R32 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R32 moderately to leave buffer against forecast error

  🟢 [LOW] R353 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R353 moderately to leave buffer against forecast error

  🟢 [LOW] R354 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R354 moderately to leave buffer against forecast error

  🟢 [LOW] R355 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R355 moderately to leave buffer against forecast error

  🟢 [LOW] R356 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R356 moderately to leave buffer against forecast error

  🟢 [LOW] R411 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R411 moderately to leave buffer against forecast error

  🟢 [LOW] R491 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R491 moderately to leave buffer against forecast error

  🟢 [LOW] R501 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R501 moderately to leave buffer against forecast error

  🟢 [LOW] R561 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R561 moderately to leave buffer against forecast error

  🟢 [LOW] R563 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R563 moderately to leave buffer against forecast error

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

  🟢 [LOW] R59 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R59 moderately to leave buffer against forecast error

  🟢 [LOW] R591 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R591 moderately to leave buffer against forecast error

  🟢 [LOW] R651 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R651 moderately to leave buffer against forecast error

  🟢 [LOW] R70 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R70 moderately to leave buffer against forecast error

  🟢 [LOW] R73 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R73 moderately to leave buffer against forecast error

  🟢 [LOW] R75 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R75 moderately to leave buffer against forecast error

  🟢 [LOW] R82 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R82 moderately to leave buffer against forecast error

  🟢 [LOW] R16 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R16 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R172 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R172 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R174 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R174 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R27 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R27 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R29 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R29 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R533 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R533 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R534 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R534 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R535 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R535 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R536 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R536 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R58 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R58 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R69 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R69 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R71 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R71 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R83 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R83 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R471 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R471 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R57 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R57 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R30 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R30 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R343 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R343 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R344 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R344 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R345 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R345 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R346 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R346 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R72 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R72 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R0 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R0 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R451 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R451 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R321 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R321 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R541 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R541 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R551 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R551 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R611 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R611 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R78 (sensitivity=0.340)
    Evidence: Maximum dual change is 85.0, mean dual change is 85.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R78 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R13 (sensitivity=0.300)

  🟢 [LOW] R147 (sensitivity=0.300)

  🟢 [LOW] R193 (sensitivity=0.300)

  🟢 [LOW] R194 (sensitivity=0.300)

  🟢 [LOW] R195 (sensitivity=0.300)

  🟢 [LOW] R196 (sensitivity=0.300)

  🟢 [LOW] R241 (sensitivity=0.300)

  🟢 [LOW] R553 (sensitivity=0.300)

  🟢 [LOW] R554 (sensitivity=0.300)

  🟢 [LOW] R555 (sensitivity=0.300)

  🟢 [LOW] R556 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (+488.61) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250625 (|objective_diff|=215,042.70)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 224,103.17
  Actual scenario: 9,060.46
  Difference: -215,042.70 (-96.0%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R171
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=2011.18, mean=2011.18
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: Maximum dual change is 2011.2, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [2] R173
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=2107.76, mean=2107.76
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: Maximum dual change is 2107.8, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [3] R167
      Sensitivity score: 0.688 | Priority: MEDIUM
      Dual change: max=81.89, mean=81.89
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: Maximum dual change is 81.9, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [4] R706
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=101.22, mean=101.22
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 101.2, indicating that forecast error materially changed the marginal value of this constraint

  [5] R707
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=216.21, mean=216.21
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 216.2, indicating that forecast error materially changed the marginal value of this constraint

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 5.53
    Dominant constraint: R171 (contribution 0.0%)

  P_c:
    Maximum change: 50.00, mean change: 7.50
    Dominant constraint: R171 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 2.60
    Dominant constraint: R171 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.25
    Dominant constraint: R173 (contribution 33.3%)

  E:
    Maximum change: 45.00, mean change: 12.66
    Dominant constraint: R171 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 129 of 129 suggestions

  🔴 [HIGH] R171 (sensitivity=0.760)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 2011.2, mean dual change is 2011.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of R171 moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to R171 in the objective to reduce sensitivity to forecast error

  🔴 [HIGH] R173 (sensitivity=0.760)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 2107.8, mean dual change is 2107.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of R173 moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to R173 in the objective to reduce sensitivity to forecast error

  🟡 [MEDIUM] R167 (sensitivity=0.688)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 81.9, mean dual change is 81.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of R167 moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to R167 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R706 (sensitivity=0.400)
    Evidence: Maximum dual change is 101.2, mean dual change is 101.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R706 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R707 (sensitivity=0.400)
    Evidence: Maximum dual change is 216.2, mean dual change is 216.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R707 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R708 (sensitivity=0.400)
    Evidence: Maximum dual change is 216.2, mean dual change is 216.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R708 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R709 (sensitivity=0.400)
    Evidence: Maximum dual change is 216.2, mean dual change is 216.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R709 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R710 (sensitivity=0.400)
    Evidence: Maximum dual change is 216.2, mean dual change is 216.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R710 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R711 (sensitivity=0.400)
    Evidence: Maximum dual change is 199.8, mean dual change is 199.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R711 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R550 (sensitivity=0.368)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R550 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R570 (sensitivity=0.367)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R570 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R420 (sensitivity=0.365)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R420 moderately to leave buffer against forecast error

  🟢 [LOW] R141 (sensitivity=0.365)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R141 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R145 (sensitivity=0.364)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R145 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R418 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R418 moderately to leave buffer against forecast error

  🟢 [LOW] R161 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R161 moderately to leave buffer against forecast error

  🟢 [LOW] R139 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R139 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R410 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R410 moderately to leave buffer against forecast error

  🟢 [LOW] R440 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R440 moderately to leave buffer against forecast error

  🟢 [LOW] R562 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R562 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R518 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R518 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R121 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R121 moderately to leave buffer against forecast error

  🟢 [LOW] R580 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R580 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R552 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R552 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R378 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R378 moderately to leave buffer against forecast error

  🟢 [LOW] R133 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R133 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R519 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R519 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R439 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R439 moderately to leave buffer against forecast error

  🟢 [LOW] R437 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R437 moderately to leave buffer against forecast error

  🟢 [LOW] R377 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R377 moderately to leave buffer against forecast error

  🟢 [LOW] R407 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R407 moderately to leave buffer against forecast error

  🟢 [LOW] R419 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R419 moderately to leave buffer against forecast error

  🟢 [LOW] R517 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R517 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R417 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R417 moderately to leave buffer against forecast error

  🟢 [LOW] R547 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R547 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R548 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R548 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R569 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R569 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R578 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R578 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R317 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R317 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R318 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R318 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R568 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R568 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R409 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R409 moderately to leave buffer against forecast error

  🟢 [LOW] R549 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R549 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R372 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R372 moderately to leave buffer against forecast error

  🟢 [LOW] R379 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R379 moderately to leave buffer against forecast error

  🟢 [LOW] R572 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R572 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R542 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R542 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R448 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R448 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R382 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R382 moderately to leave buffer against forecast error

  🟢 [LOW] R579 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R579 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R411 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R411 moderately to leave buffer against forecast error

  🟢 [LOW] R319 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R319 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R577 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R577 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R441 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R441 moderately to leave buffer against forecast error

  🟢 [LOW] R567 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R567 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R402 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R402 moderately to leave buffer against forecast error

  🟢 [LOW] R421 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R421 moderately to leave buffer against forecast error

  🟢 [LOW] R521 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R521 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R381 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R381 moderately to leave buffer against forecast error

  🟢 [LOW] R321 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R321 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R0 moderately to leave buffer against forecast error

  🟢 [LOW] R15 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R15 moderately to leave buffer against forecast error

  🟢 [LOW] R33 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R33 moderately to leave buffer against forecast error

  🟢 [LOW] R353 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R353 moderately to leave buffer against forecast error

  🟢 [LOW] R354 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R354 moderately to leave buffer against forecast error

  🟢 [LOW] R355 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R355 moderately to leave buffer against forecast error

  🟢 [LOW] R356 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R356 moderately to leave buffer against forecast error

  🟢 [LOW] R40 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R40 moderately to leave buffer against forecast error

  🟢 [LOW] R491 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R491 moderately to leave buffer against forecast error

  🟢 [LOW] R533 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R533 moderately to leave buffer against forecast error

  🟢 [LOW] R534 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R534 moderately to leave buffer against forecast error

  🟢 [LOW] R535 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R535 moderately to leave buffer against forecast error

  🟢 [LOW] R536 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R536 moderately to leave buffer against forecast error

  🟢 [LOW] R541 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R541 moderately to leave buffer against forecast error

  🟢 [LOW] R545 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R545 moderately to leave buffer against forecast error

  🟢 [LOW] R555 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R555 moderately to leave buffer against forecast error

  🟢 [LOW] R56 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R56 moderately to leave buffer against forecast error

  🟢 [LOW] R565 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R565 moderately to leave buffer against forecast error

  🟢 [LOW] R575 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R575 moderately to leave buffer against forecast error

  🟢 [LOW] R585 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R585 moderately to leave buffer against forecast error

  🟢 [LOW] R59 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R59 moderately to leave buffer against forecast error

  🟢 [LOW] R613 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R613 moderately to leave buffer against forecast error

  🟢 [LOW] R614 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R614 moderately to leave buffer against forecast error

  🟢 [LOW] R615 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R615 moderately to leave buffer against forecast error

  🟢 [LOW] R616 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R616 moderately to leave buffer against forecast error

  🟢 [LOW] R631 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R631 moderately to leave buffer against forecast error

  🟢 [LOW] R641 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R641 moderately to leave buffer against forecast error

  🟢 [LOW] R651 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R651 moderately to leave buffer against forecast error

  🟢 [LOW] R661 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R661 moderately to leave buffer against forecast error

  🟢 [LOW] R67 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R67 moderately to leave buffer against forecast error

  🟢 [LOW] R671 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R671 moderately to leave buffer against forecast error

  🟢 [LOW] R69 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R69 moderately to leave buffer against forecast error

  🟢 [LOW] R71 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R71 moderately to leave buffer against forecast error

  🟢 [LOW] R73 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R73 moderately to leave buffer against forecast error

  🟢 [LOW] R75 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R75 moderately to leave buffer against forecast error

  🟢 [LOW] R76 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R76 moderately to leave buffer against forecast error

  🟢 [LOW] R78 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R78 moderately to leave buffer against forecast error

  🟢 [LOW] R85 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R85 moderately to leave buffer against forecast error

  🟢 [LOW] R1 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R1 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R14 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R14 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R375 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R375 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R385 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R385 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R405 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R405 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R41 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R41 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R551 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R551 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R57 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R57 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R571 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R571 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R58 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R58 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R581 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R581 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R582 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R582 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R66 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R66 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R79 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R79 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R72 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R72 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R23 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R23 to prevent forecast error from causing the constraint to be overlooked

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

  🟢 [LOW] R80 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R80 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R30 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R30 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R343 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R343 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R344 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R344 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R345 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R345 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R346 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R346 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R591 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R591 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R331 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R331 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R149 (sensitivity=0.300)

  🟢 [LOW] R175 (sensitivity=0.300)

  🟢 [LOW] R310 (sensitivity=0.300)

[Overall Diagnosis]
  Highly sensitive constraints: ['R171', 'R173']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-191.70) and is the main trigger of constraint sensitivity

[Top 150 Constraint Attribution Report Across Remaining Periods]
  Aggregated from 24 remaining periods; showing top 150 of 720 constraints by average sensitivity.

  [1] R708
    Average sensitivity: 0.391 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=1879.107, dual_mean=1879.107, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Maximum dual change is 2557.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [2] R709
    Average sensitivity: 0.385 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=1977.958, dual_mean=1977.958, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Maximum dual change is 2557.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [3] R707
    Average sensitivity: 0.359 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=854.589, dual_mean=854.589, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [4] R710
    Average sensitivity: 0.358 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=1661.719, dual_mean=1661.719, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [5] R711
    Average sensitivity: 0.334 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=374.442, dual_mean=374.442, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [6] R565
    Average sensitivity: 0.311 | Max sensitivity: 0.369 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.089, dual_mean=0.089, binding=0.458, slack_max_ratio=16651149.754, slack_mean_ratio=16651149.754
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [7] R712
    Average sensitivity: 0.280 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=225.232, dual_mean=225.232, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [8] R555
    Average sensitivity: 0.279 | Max sensitivity: 0.370 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.170, dual_mean=0.170, binding=0.667, slack_max_ratio=16240249.723, slack_mean_ratio=16240249.723
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [9] R553
    Average sensitivity: 0.272 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.625, slack_max_ratio=13468107.862, slack_mean_ratio=13468107.862
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [10] R554
    Average sensitivity: 0.272 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.625, slack_max_ratio=13468107.862, slack_mean_ratio=13468107.862
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [11] R556
    Average sensitivity: 0.272 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.625, slack_max_ratio=13468107.862, slack_mean_ratio=13468107.862
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [12] R168
    Average sensitivity: 0.268 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=403.583, dual_mean=403.583, binding=0.042, slack_max_ratio=0.042, slack_mean_ratio=0.042
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [13] R563
    Average sensitivity: 0.266 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=10401149.754, slack_mean_ratio=10401149.754
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [14] R564
    Average sensitivity: 0.266 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=10401149.754, slack_mean_ratio=10401149.754
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [15] R566
    Average sensitivity: 0.266 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=10401149.754, slack_mean_ratio=10401149.754
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [16] R74
    Average sensitivity: 0.257 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.542, slack_max_ratio=6911016.059, slack_mean_ratio=6911016.059
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [17] R713
    Average sensitivity: 0.243 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=84.679, dual_mean=84.679, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [18] R541
    Average sensitivity: 0.240 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.667, slack_max_ratio=1338.823, slack_mean_ratio=1338.823
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [19] R591
    Average sensitivity: 0.235 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.583, slack_max_ratio=0.750, slack_mean_ratio=0.750
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [20] R77
    Average sensitivity: 0.223 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.583, slack_max_ratio=22916666.836, slack_mean_ratio=22916666.836
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [21] R73
    Average sensitivity: 0.222 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.583, slack_max_ratio=18750000.252, slack_mean_ratio=18750000.252
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [22] R714
    Average sensitivity: 0.222 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=75.005, dual_mean=75.005, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [23] R68
    Average sensitivity: 0.219 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=2.279, dual_mean=2.279, binding=0.583, slack_max_ratio=18046600.130, slack_mean_ratio=18046600.130
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [24] R71
    Average sensitivity: 0.216 | Max sensitivity: 0.760 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=55.851, dual_mean=55.851, binding=0.500, slack_max_ratio=12498662.062, slack_mean_ratio=12498662.062
    Priority counts: HIGH=1, MEDIUM=0, LOW=23
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [25] R706
    Average sensitivity: 0.211 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=55.823, dual_mean=55.823, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [26] R173
    Average sensitivity: 0.207 | Max sensitivity: 0.760 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=150.151, dual_mean=150.151, binding=0.333, slack_max_ratio=14583333.377, slack_mean_ratio=14583333.377
    Priority counts: HIGH=5, MEDIUM=1, LOW=18
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [27] R171
    Average sensitivity: 0.202 | Max sensitivity: 0.760 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=78.717, dual_mean=78.717, binding=0.250, slack_max_ratio=12500000.167, slack_mean_ratio=12500000.167
    Priority counts: HIGH=6, MEDIUM=0, LOW=18
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [28] R641
    Average sensitivity: 0.202 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=22755.837, slack_mean_ratio=22755.837
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [29] R69
    Average sensitivity: 0.195 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.542, slack_max_ratio=8331995.511, slack_mean_ratio=8331995.511
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [30] R1
    Average sensitivity: 0.195 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.542, slack_max_ratio=12500000.292, slack_mean_ratio=12500000.292
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [31] R0
    Average sensitivity: 0.195 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.542, slack_max_ratio=12446317.803, slack_mean_ratio=12446317.803
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [32] R581
    Average sensitivity: 0.195 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.542, slack_max_ratio=2095377.532, slack_mean_ratio=2095377.532
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [33] R70
    Average sensitivity: 0.192 | Max sensitivity: 0.760 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=53.695, dual_mean=53.695, binding=0.417, slack_max_ratio=7607235.654, slack_mean_ratio=7607235.654
    Priority counts: HIGH=1, MEDIUM=0, LOW=23
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [34] R172
    Average sensitivity: 0.188 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=31.782, dual_mean=31.782, binding=0.292, slack_max_ratio=0.292, slack_mean_ratio=0.292
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [35] R431
    Average sensitivity: 0.188 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=1071340.699, slack_mean_ratio=1071340.699
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [36] R715
    Average sensitivity: 0.186 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=46.426, dual_mean=46.426, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [37] R76
    Average sensitivity: 0.185 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=69.978, dual_mean=69.978, binding=0.375, slack_max_ratio=3460950.778, slack_mean_ratio=3460950.778
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [38] R551
    Average sensitivity: 0.177 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.458, slack_max_ratio=0.500, slack_mean_ratio=0.500
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [39] R601
    Average sensitivity: 0.177 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.458, slack_max_ratio=0.500, slack_mean_ratio=0.500
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [40] R441
    Average sensitivity: 0.176 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=2023723.576, slack_mean_ratio=2023723.576
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [41] R32
    Average sensitivity: 0.175 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=4440309.895, slack_mean_ratio=4440309.895
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [42] R401
    Average sensitivity: 0.173 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=4066.829, slack_mean_ratio=4066.829
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [43] R471
    Average sensitivity: 0.168 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.004, dual_mean=0.004, binding=0.292, slack_max_ratio=4572151.751, slack_mean_ratio=4572151.751
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [44] R545
    Average sensitivity: 0.166 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.099, dual_mean=0.099, binding=0.250, slack_max_ratio=8333333.935, slack_mean_ratio=8333333.935
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [45] R543
    Average sensitivity: 0.165 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=6250000.644, slack_mean_ratio=6250000.644
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [46] R544
    Average sensitivity: 0.165 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=6250000.644, slack_mean_ratio=6250000.644
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [47] R546
    Average sensitivity: 0.165 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=6250000.644, slack_mean_ratio=6250000.644
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [48] R75
    Average sensitivity: 0.165 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.458, slack_max_ratio=20833333.375, slack_mean_ratio=20833333.375
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [49] R55
    Average sensitivity: 0.164 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=7540096.689, slack_mean_ratio=7540096.689
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [50] R575
    Average sensitivity: 0.163 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=9022142.386, slack_mean_ratio=9022142.386
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [51] R28
    Average sensitivity: 0.163 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=3448212.321, slack_mean_ratio=3448212.321
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [52] R79
    Average sensitivity: 0.163 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=4165329.420, slack_mean_ratio=4165329.420
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [53] R5
    Average sensitivity: 0.155 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=4166667.024, slack_mean_ratio=4166667.024
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [54] R72
    Average sensitivity: 0.152 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=8.206, dual_mean=8.206, binding=0.375, slack_max_ratio=3740249.421, slack_mean_ratio=3740249.421
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [55] R572
    Average sensitivity: 0.151 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.178, dual_mean=0.178, binding=0.417, slack_max_ratio=0.417, slack_mean_ratio=0.417
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [56] R461
    Average sensitivity: 0.150 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=222181.315, slack_mean_ratio=222181.315
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [57] R531
    Average sensitivity: 0.150 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=1338.573, slack_mean_ratio=1338.573
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [58] R469
    Average sensitivity: 0.147 | Max sensitivity: 0.362 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.078, dual_mean=0.078, binding=0.333, slack_max_ratio=6250000.298, slack_mean_ratio=6250000.298
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [59] R481
    Average sensitivity: 0.146 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.002, dual_mean=0.002, binding=0.250, slack_max_ratio=1950263.282, slack_mean_ratio=1950263.282
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [60] R467
    Average sensitivity: 0.139 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.070, dual_mean=0.070, binding=0.333, slack_max_ratio=7638889.076, slack_mean_ratio=7638889.076
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [61] R371
    Average sensitivity: 0.139 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=1139047.436, slack_mean_ratio=1139047.436
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [62] R577
    Average sensitivity: 0.135 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.029, dual_mean=0.029, binding=0.375, slack_max_ratio=2083333.667, slack_mean_ratio=2083333.667
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [63] R4
    Average sensitivity: 0.135 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=13042894.284, slack_mean_ratio=13042894.284
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [64] R611
    Average sensitivity: 0.135 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=0.375, slack_mean_ratio=0.375
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [65] R170
    Average sensitivity: 0.135 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=122.722, dual_mean=122.722, binding=0.042, slack_max_ratio=0.042, slack_mean_ratio=0.042
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [66] R705
    Average sensitivity: 0.133 | Max sensitivity: 0.348 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=33.158, dual_mean=33.158, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [67] R83
    Average sensitivity: 0.133 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=16666667.284, slack_mean_ratio=16666667.284
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [68] R501
    Average sensitivity: 0.132 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.125, slack_max_ratio=168136.061, slack_mean_ratio=168136.061
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [69] R428
    Average sensitivity: 0.131 | Max sensitivity: 0.363 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.117, dual_mean=0.117, binding=0.292, slack_max_ratio=10058518.875, slack_mean_ratio=10058518.875
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [70] R344
    Average sensitivity: 0.130 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=2040949.041, slack_mean_ratio=2040949.041
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [71] R345
    Average sensitivity: 0.130 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=2040949.041, slack_mean_ratio=2040949.041
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [72] R346
    Average sensitivity: 0.130 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=2040949.041, slack_mean_ratio=2040949.041
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [73] R717
    Average sensitivity: 0.129 | Max sensitivity: 0.340 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=32.173, dual_mean=32.173, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [74] R689
    Average sensitivity: 0.127 | Max sensitivity: 0.299 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=31.750, dual_mean=31.750, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [75] R427
    Average sensitivity: 0.127 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.027, dual_mean=0.027, binding=0.250, slack_max_ratio=7713765.262, slack_mean_ratio=7713765.262
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [76] R573
    Average sensitivity: 0.127 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.167, slack_max_ratio=4166667.150, slack_mean_ratio=4166667.150
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [77] R574
    Average sensitivity: 0.127 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.167, slack_max_ratio=4166667.150, slack_mean_ratio=4166667.150
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [78] R576
    Average sensitivity: 0.127 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.167, slack_max_ratio=4166667.150, slack_mean_ratio=4166667.150
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [79] R429
    Average sensitivity: 0.127 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.025, dual_mean=0.025, binding=0.250, slack_max_ratio=7783538.903, slack_mean_ratio=7783538.903
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [80] R451
    Average sensitivity: 0.125 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.001, dual_mean=0.001, binding=0.250, slack_max_ratio=420681.504, slack_mean_ratio=420681.504
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [81] R580
    Average sensitivity: 0.124 | Max sensitivity: 0.430 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=1.125, dual_mean=1.125, binding=0.333, slack_max_ratio=2083333.625, slack_mean_ratio=2083333.625
    Priority counts: HIGH=0, MEDIUM=1, LOW=23
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [82] R716
    Average sensitivity: 0.122 | Max sensitivity: 0.280 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=30.387, dual_mean=30.387, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [83] R578
    Average sensitivity: 0.120 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.058, dual_mean=0.058, binding=0.333, slack_max_ratio=2083333.625, slack_mean_ratio=2083333.625
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [84] R579
    Average sensitivity: 0.120 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.025, dual_mean=0.025, binding=0.333, slack_max_ratio=2083333.625, slack_mean_ratio=2083333.625
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [85] R30
    Average sensitivity: 0.120 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=2040948.884, slack_mean_ratio=2040948.884
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [86] R33
    Average sensitivity: 0.120 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=14581995.177, slack_mean_ratio=14581995.177
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [87] R34
    Average sensitivity: 0.120 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=5554342.416, slack_mean_ratio=5554342.416
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [88] R651
    Average sensitivity: 0.120 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=10705.667, slack_mean_ratio=10705.667
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [89] R511
    Average sensitivity: 0.119 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.083, slack_max_ratio=5353.152, slack_mean_ratio=5353.152
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [90] R167
    Average sensitivity: 0.119 | Max sensitivity: 0.760 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=38.630, dual_mean=38.630, binding=0.167, slack_max_ratio=8326644.544, slack_mean_ratio=8326644.544
    Priority counts: HIGH=2, MEDIUM=0, LOW=22
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [91] R9
    Average sensitivity: 0.118 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=5208333.609, slack_mean_ratio=5208333.609
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [92] R354
    Average sensitivity: 0.117 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.083, slack_max_ratio=2356976.695, slack_mean_ratio=2356976.695
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [93] R355
    Average sensitivity: 0.117 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.083, slack_max_ratio=2356976.695, slack_mean_ratio=2356976.695
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [94] R356
    Average sensitivity: 0.117 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.083, slack_max_ratio=2356976.695, slack_mean_ratio=2356976.695
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [95] R621
    Average sensitivity: 0.117 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=0.333, slack_mean_ratio=0.333
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [96] R704
    Average sensitivity: 0.117 | Max sensitivity: 0.284 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=29.351, dual_mean=29.351, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [97] R343
    Average sensitivity: 0.116 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.125, dual_mean=0.125, binding=0.250, slack_max_ratio=2040949.000, slack_mean_ratio=2040949.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [98] R311
    Average sensitivity: 0.115 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.001, dual_mean=0.001, binding=0.167, slack_max_ratio=1216644.756, slack_mean_ratio=1216644.756
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [99] R491
    Average sensitivity: 0.115 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.001, dual_mean=0.001, binding=0.292, slack_max_ratio=2149427.088, slack_mean_ratio=2149427.088
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [100] R631
    Average sensitivity: 0.114 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=4014.792, slack_mean_ratio=4014.792
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [101] R35
    Average sensitivity: 0.112 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=8331995.285, slack_mean_ratio=8331995.285
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [102] R271
    Average sensitivity: 0.112 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=1314687.399, slack_mean_ratio=1314687.399
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [103] R497
    Average sensitivity: 0.111 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.056, dual_mean=0.056, binding=0.292, slack_max_ratio=3689050.624, slack_mean_ratio=3689050.624
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [104] R117
    Average sensitivity: 0.111 | Max sensitivity: 0.362 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.060, dual_mean=0.060, binding=0.250, slack_max_ratio=8293187.548, slack_mean_ratio=8293187.548
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [105] R291
    Average sensitivity: 0.109 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=1273628.759, slack_mean_ratio=1273628.759
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [106] R57
    Average sensitivity: 0.108 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=3123662.037, slack_mean_ratio=3123662.037
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [107] R437
    Average sensitivity: 0.108 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.040, dual_mean=0.040, binding=0.208, slack_max_ratio=1607055.577, slack_mean_ratio=1607055.577
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [108] R80
    Average sensitivity: 0.107 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=9022142.071, slack_mean_ratio=9022142.071
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [109] R690
    Average sensitivity: 0.106 | Max sensitivity: 0.250 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=26.582, dual_mean=26.582, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [110] R281
    Average sensitivity: 0.106 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.125, slack_max_ratio=418005.230, slack_mean_ratio=418005.230
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [111] R119
    Average sensitivity: 0.105 | Max sensitivity: 0.364 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.088, dual_mean=0.088, binding=0.292, slack_max_ratio=7455609.423, slack_mean_ratio=7455609.423
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [112] R391
    Average sensitivity: 0.105 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.125, slack_max_ratio=406831.002, slack_mean_ratio=406831.002
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [113] R85
    Average sensitivity: 0.105 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=12500000.042, slack_mean_ratio=12500000.042
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [114] R411
    Average sensitivity: 0.105 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.167, slack_max_ratio=1376.544, slack_mean_ratio=1376.544
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [115] R353
    Average sensitivity: 0.105 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.083, slack_max_ratio=2356976.612, slack_mean_ratio=2356976.612
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [116] R29
    Average sensitivity: 0.105 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=6250000.167, slack_mean_ratio=6250000.167
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [117] R571
    Average sensitivity: 0.105 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=0.292, slack_mean_ratio=0.292
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [118] R561
    Average sensitivity: 0.105 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=0.292, slack_mean_ratio=0.292
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [119] R333
    Average sensitivity: 0.105 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.002, dual_mean=0.002, binding=0.125, slack_max_ratio=0.324, slack_mean_ratio=0.324
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [120] R334
    Average sensitivity: 0.105 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.125, slack_max_ratio=0.324, slack_mean_ratio=0.324
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [121] R335
    Average sensitivity: 0.105 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.125, slack_max_ratio=0.324, slack_mean_ratio=0.324
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [122] R336
    Average sensitivity: 0.105 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.125, slack_max_ratio=0.324, slack_mean_ratio=0.324
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [123] R718
    Average sensitivity: 0.104 | Max sensitivity: 0.280 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=25.975, dual_mean=25.975, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [124] R81
    Average sensitivity: 0.103 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=4166666.875, slack_mean_ratio=4166666.875
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [125] R51
    Average sensitivity: 0.102 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=156208.111, slack_mean_ratio=156208.111
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [126] R166
    Average sensitivity: 0.101 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=10.701, dual_mean=10.701, binding=0.167, slack_max_ratio=0.167, slack_mean_ratio=0.167
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [127] R719
    Average sensitivity: 0.101 | Max sensitivity: 0.280 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=25.183, dual_mean=25.183, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [128] R261
    Average sensitivity: 0.101 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.167, slack_max_ratio=2878525.526, slack_mean_ratio=2878525.526
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [129] R583
    Average sensitivity: 0.100 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=4166666.876, slack_mean_ratio=4166666.876
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [130] R584
    Average sensitivity: 0.100 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=4166666.876, slack_mean_ratio=4166666.876
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [131] R586
    Average sensitivity: 0.100 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=4166666.876, slack_mean_ratio=4166666.876
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [132] R533
    Average sensitivity: 0.099 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.006, dual_mean=0.006, binding=0.125, slack_max_ratio=4166667.211, slack_mean_ratio=4166667.211
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [133] R534
    Average sensitivity: 0.099 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.125, slack_max_ratio=4166667.211, slack_mean_ratio=4166667.211
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [134] R535
    Average sensitivity: 0.099 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.125, slack_max_ratio=4166667.211, slack_mean_ratio=4166667.211
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [135] R536
    Average sensitivity: 0.099 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.125, slack_max_ratio=4166667.211, slack_mean_ratio=4166667.211
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [136] R691
    Average sensitivity: 0.099 | Max sensitivity: 0.225 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=24.693, dual_mean=24.693, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [137] R692
    Average sensitivity: 0.098 | Max sensitivity: 0.197 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=24.411, dual_mean=24.411, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [138] R279
    Average sensitivity: 0.097 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.014, dual_mean=0.014, binding=0.250, slack_max_ratio=3569550.846, slack_mean_ratio=3569550.846
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [139] R157
    Average sensitivity: 0.097 | Max sensitivity: 0.366 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.393, dual_mean=0.393, binding=0.250, slack_max_ratio=4227983.039, slack_mean_ratio=4227983.039
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [140] R499
    Average sensitivity: 0.097 | Max sensitivity: 0.362 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.085, dual_mean=0.085, binding=0.250, slack_max_ratio=3689050.582, slack_mean_ratio=3689050.582
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [141] R479
    Average sensitivity: 0.096 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.069, dual_mean=0.069, binding=0.208, slack_max_ratio=2643369.371, slack_mean_ratio=2643369.371
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [142] R688
    Average sensitivity: 0.096 | Max sensitivity: 0.250 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=24.016, dual_mean=24.016, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [143] R301
    Average sensitivity: 0.095 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.125, slack_max_ratio=937500.208, slack_mean_ratio=937500.208
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [144] R687
    Average sensitivity: 0.095 | Max sensitivity: 0.250 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=23.687, dual_mean=23.687, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [145] R603
    Average sensitivity: 0.094 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.167, slack_max_ratio=8333333.534, slack_mean_ratio=8333333.534
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [146] R604
    Average sensitivity: 0.094 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.167, slack_max_ratio=8333333.534, slack_mean_ratio=8333333.534
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [147] R605
    Average sensitivity: 0.094 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.167, slack_max_ratio=8333333.534, slack_mean_ratio=8333333.534
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [148] R606
    Average sensitivity: 0.094 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.167, slack_max_ratio=8333333.534, slack_mean_ratio=8333333.534
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [149] R430
    Average sensitivity: 0.093 | Max sensitivity: 0.366 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=0.273, dual_mean=0.273, binding=0.250, slack_max_ratio=7489524.592, slack_mean_ratio=7489524.592
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

  [150] R686
    Average sensitivity: 0.092 | Max sensitivity: 0.250 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 112,558.91
    Average changes: dual_max=23.087, dual_mean=23.087, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250614', '20250620', '20250605', '20250621', '20250610']

============================================================
