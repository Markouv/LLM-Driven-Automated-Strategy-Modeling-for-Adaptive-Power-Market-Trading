
============================================================
Batch Attribution Analysis Report
============================================================

[Per-Period Objective Summary] (31 periods)
  20250701: objective_diff=-5,771.89, top_constraint=R708, worst_forecast=P_E_hat
  20250702: objective_diff=-6,471.02, top_constraint=R708, worst_forecast=P_E_hat
  20250703: objective_diff=-10,445.64, top_constraint=R708, worst_forecast=P_E_hat
  20250704: objective_diff=-7,699.59, top_constraint=R185, worst_forecast=P_E_hat
  20250705: objective_diff=-306.43, top_constraint=R149, worst_forecast=P_E_hat
  20250706: objective_diff=-3,791.64, top_constraint=R400, worst_forecast=P_E_hat
  20250707: objective_diff=-7,723.94, top_constraint=R708, worst_forecast=P_E_hat
  20250708: objective_diff=+1,631.90, top_constraint=R139, worst_forecast=P_E_hat
  20250709: objective_diff=-1,018.94, top_constraint=R141, worst_forecast=P_E_hat
  20250710: objective_diff=-3,479.49, top_constraint=R137, worst_forecast=P_E_hat
  20250711: objective_diff=-3,115.82, top_constraint=R430, worst_forecast=P_E_hat
  20250712: objective_diff=+1,081.81, top_constraint=R438, worst_forecast=P_E_hat
  20250713: objective_diff=-944.64, top_constraint=R460, worst_forecast=P_E_hat
  20250714: objective_diff=-7,586.00, top_constraint=R708, worst_forecast=P_E_hat
  20250715: objective_diff=-4,907.87, top_constraint=R115, worst_forecast=P_E_hat
  20250716: objective_diff=-2,241.90, top_constraint=R480, worst_forecast=P_E_hat
  20250717: objective_diff=-6,967.06, top_constraint=R708, worst_forecast=P_E_hat
  20250718: objective_diff=-784.90, top_constraint=R498, worst_forecast=P_E_hat
  20250719: objective_diff=-655.87, top_constraint=R158, worst_forecast=P_E_hat
  20250720: objective_diff=+1,069.73, top_constraint=R153, worst_forecast=P_E_hat
  20250721: objective_diff=+377.83, top_constraint=R148, worst_forecast=P_E_hat
  20250722: objective_diff=+1,607.39, top_constraint=R440, worst_forecast=P_E_hat
  20250723: objective_diff=-492.75, top_constraint=R430, worst_forecast=P_E_hat
  20250724: objective_diff=+1,280.09, top_constraint=R159, worst_forecast=P_E_hat
  20250725: objective_diff=-579.10, top_constraint=R163, worst_forecast=P_E_hat
  20250726: objective_diff=-548.71, top_constraint=R460, worst_forecast=P_E_hat
  20250727: objective_diff=-3,781.82, top_constraint=R163, worst_forecast=P_E_hat
  20250728: objective_diff=-4,126.90, top_constraint=R149, worst_forecast=P_E_hat
  20250729: objective_diff=-6,764.45, top_constraint=R25, worst_forecast=P_E_hat
  20250730: objective_diff=-5,879.70, top_constraint=R163, worst_forecast=P_E_hat
  20250731: objective_diff=-5,632.84, top_constraint=R711, worst_forecast=P_E_hat

[Optimization Model Attribution Across Periods]

============================================================
Batch Attribution Summary
============================================================

[High-Frequency Sensitive Constraints Across Periods] (31 periods)

  R25:
    Frequency: 1/31 (3.2%)
    Average sensitivity: 0.478
    Average dual change: 29.44
    Cumulative active-set change: 1 intervals

[Objective Difference Statistics]
  Mean: -3053.88
  Standard deviation: 3377.42
  Max: +1631.90
  Min: -10445.64

[Batch Forecast Bias Summary]
  P_E_hat: avg_MAE=29.85, avg_RMSE=38.86, avg_MBE=-15.07, normal_ratio=0.23, heavy_tail_ratio=0.87, 

[Pooled Forecast-vs-Actual Statistical Analysis Across All Periods]

[Forecast Error Statistics]
  P_E_hat: MAE=29.85, bias=-15.07, MAPE=53.5%

[Forecast-vs-Actual Bias Statistical Analysis]
  Features analyzed: 1
  Worst feature by RMSE: P_E_hat (RMSE=40.77)
  Non-normal features: ['P_E_hat']
  Heavy-tail features: ['P_E_hat']
  Unreliable features: ['P_E_hat']
  Showing top 1 of 1 feature bias reports

  [Feature] P_E_hat
    Accuracy: MAE=29.85, RMSE=40.77, MAPE=53.46%, MBE=-15.07, R2=0.605
    Distribution: std=37.88, skew=+2.52, kurtosis=+11.35, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-59.82, P50=-18.35, P95=48.22, heavy_tail=True (extreme_ratio=5.04%)
    Temporal: serial_corr=True, trend=稳定 (+1.61)
    Conditional: high_vol_mape=0.00%, calm_mape=53.46%, direction_acc=87.10%
    Usability: INVALID | The forecast is invalid and the arbitrage logic cannot be trusted. | Recommended action: Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.

[Batch Summary Rows]

  Period: 20250701
    objective_pred: 20453.9
    objective_true: 14682
    objective_diff: -5771.89
    objective_diff_pct: -28.22
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R708
    top_sensitivity_score: 0.4
    total_binding_change: 58
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 40.71
    overall_diagnosis: P_E_hat has the largest systematic bias (-10.08) and is the main trigger of constraint sensitivity
    top1_constraint: R708
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 106.264
    top2_constraint: R709
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 106.264
    top3_constraint: R710
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 106.264

  Period: 20250702
    objective_pred: 23969.2
    objective_true: 17498.2
    objective_diff: -6471.02
    objective_diff_pct: -27
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R708
    top_sensitivity_score: 0.4
    total_binding_change: 43
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 33.9
    overall_diagnosis: P_E_hat has the largest systematic bias (-16.35) and is the main trigger of constraint sensitivity
    top1_constraint: R708
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 123.192
    top2_constraint: R709
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 123.192
    top3_constraint: R710
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 123.192

  Period: 20250703
    objective_pred: 31028.3
    objective_true: 20582.7
    objective_diff: -10445.6
    objective_diff_pct: -33.66
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R708
    top_sensitivity_score: 0.4
    total_binding_change: 49
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 46.1
    overall_diagnosis: P_E_hat has the largest systematic bias (+19.89) and is the main trigger of constraint sensitivity
    top1_constraint: R708
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 213.009
    top2_constraint: R709
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 213.009
    top3_constraint: R710
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 213.009

  Period: 20250704
    objective_pred: 22758.9
    objective_true: 15059.3
    objective_diff: -7699.59
    objective_diff_pct: -33.83
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R185
    top_sensitivity_score: 0.393
    total_binding_change: 104
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 35.79
    overall_diagnosis: P_E_hat has the largest systematic bias (-9.59) and is the main trigger of constraint sensitivity
    top1_constraint: R185
    top1_sensitivity: 0.392734
    top1_binding_change: 1
    top1_dual_max_change: 8.18359
    top2_constraint: R150
    top2_sensitivity: 0.366231
    top2_binding_change: 1
    top2_dual_max_change: 1.55777
    top3_constraint: R154
    top3_sensitivity: 0.365169
    top3_binding_change: 1
    top3_dual_max_change: 1.29231

  Period: 20250705
    objective_pred: 5101.33
    objective_true: 4794.9
    objective_diff: -306.43
    objective_diff_pct: -6.01
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R149
    top_sensitivity_score: 0.361
    total_binding_change: 43
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 28.3
    overall_diagnosis: P_E_hat has the largest systematic bias (-18.72) and is the main trigger of constraint sensitivity
    top1_constraint: R149
    top1_sensitivity: 0.36079
    top1_binding_change: 1
    top1_dual_max_change: 0.197442
    top2_constraint: R458
    top2_sensitivity: 0.360763
    top2_binding_change: -1
    top2_dual_max_change: 0.190833
    top3_constraint: R457
    top3_sensitivity: 0.36076
    top3_binding_change: -1
    top3_dual_max_change: 0.19

  Period: 20250706
    objective_pred: 11589.4
    objective_true: 7797.79
    objective_diff: -3791.64
    objective_diff_pct: -32.72
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R400
    top_sensitivity_score: 0.364
    total_binding_change: 73
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 22.89
    overall_diagnosis: P_E_hat has the largest systematic bias (-3.95) and is the main trigger of constraint sensitivity
    top1_constraint: R400
    top1_sensitivity: 0.363833
    top1_binding_change: 1
    top1_dual_max_change: 0.958333
    top2_constraint: R137
    top2_sensitivity: 0.363833
    top2_binding_change: -1
    top2_dual_max_change: 0.958333
    top3_constraint: R149
    top3_sensitivity: 0.362847
    top3_binding_change: 1
    top3_dual_max_change: 0.711667

  Period: 20250707
    objective_pred: 17287.3
    objective_true: 9563.39
    objective_diff: -7723.94
    objective_diff_pct: -44.68
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R708
    top_sensitivity_score: 0.4
    total_binding_change: 73
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 31.87
    overall_diagnosis: P_E_hat has the largest systematic bias (-3.89) and is the main trigger of constraint sensitivity
    top1_constraint: R708
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 116.689
    top2_constraint: R709
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 116.689
    top3_constraint: R710
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 116.689

  Period: 20250708
    objective_pred: 11499
    objective_true: 13130.9
    objective_diff: 1631.9
    objective_diff_pct: 14.19
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R139
    top_sensitivity_score: 0.367
    total_binding_change: 57
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 27.91
    overall_diagnosis: P_E_hat has the largest systematic bias (-24.79) and is the main trigger of constraint sensitivity
    top1_constraint: R139
    top1_sensitivity: 0.367236
    top1_binding_change: -1
    top1_dual_max_change: 1.80893
    top2_constraint: R490
    top2_sensitivity: 0.364122
    top2_binding_change: 1
    top2_dual_max_change: 1.03054
    top3_constraint: R450
    top3_sensitivity: 0.362193
    top3_binding_change: 1
    top3_dual_max_change: 0.548185

  Period: 20250709
    objective_pred: 14359.6
    objective_true: 13340.6
    objective_diff: -1018.94
    objective_diff_pct: -7.1
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R141
    top_sensitivity_score: 0.367
    total_binding_change: 70
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 32.06
    overall_diagnosis: P_E_hat has the largest systematic bias (-30.65) and is the main trigger of constraint sensitivity
    top1_constraint: R141
    top1_sensitivity: 0.366772
    top1_binding_change: 1
    top1_dual_max_change: 1.69293
    top2_constraint: R460
    top2_sensitivity: 0.362602
    top2_binding_change: 1
    top2_dual_max_change: 0.650436
    top3_constraint: R107
    top3_sensitivity: 0.36231
    top3_binding_change: 1
    top3_dual_max_change: 0.5775

  Period: 20250710
    objective_pred: 9361.43
    objective_true: 5881.93
    objective_diff: -3479.49
    objective_diff_pct: -37.17
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R137
    top_sensitivity_score: 0.362
    total_binding_change: 77
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 28.16
    overall_diagnosis: P_E_hat has the largest systematic bias (-18.70) and is the main trigger of constraint sensitivity
    top1_constraint: R137
    top1_sensitivity: 0.361983
    top1_binding_change: 1
    top1_dual_max_change: 0.495833
    top2_constraint: R398
    top2_sensitivity: 0.361983
    top2_binding_change: -1
    top2_dual_max_change: 0.495833
    top3_constraint: R149
    top3_sensitivity: 0.361484
    top3_binding_change: 1
    top3_dual_max_change: 0.370943

  Period: 20250711
    objective_pred: 11069.7
    objective_true: 7953.85
    objective_diff: -3115.82
    objective_diff_pct: -28.15
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R430
    top_sensitivity_score: 0.365
    total_binding_change: 69
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 23.49
    overall_diagnosis: P_E_hat has the largest systematic bias (-7.41) and is the main trigger of constraint sensitivity
    top1_constraint: R430
    top1_sensitivity: 0.365103
    top1_binding_change: 1
    top1_dual_max_change: 1.27583
    top2_constraint: R149
    top2_sensitivity: 0.363041
    top2_binding_change: 1
    top2_dual_max_change: 0.760158
    top3_constraint: R458
    top3_sensitivity: 0.362873
    top3_binding_change: -1
    top3_dual_max_change: 0.718333

  Period: 20250712
    objective_pred: 10257.3
    objective_true: 11339.1
    objective_diff: 1081.81
    objective_diff_pct: 10.55
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R438
    top_sensitivity_score: 0.364
    total_binding_change: 52
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 23.58
    overall_diagnosis: P_E_hat has the largest systematic bias (-23.45) and is the main trigger of constraint sensitivity
    top1_constraint: R438
    top1_sensitivity: 0.364354
    top1_binding_change: 1
    top1_dual_max_change: 1.08855
    top2_constraint: R230
    top2_sensitivity: 0.36274
    top2_binding_change: -1
    top2_dual_max_change: 0.684894
    top3_constraint: R155
    top3_sensitivity: 0.361292
    top3_binding_change: 1
    top3_dual_max_change: 0.322995

  Period: 20250713
    objective_pred: 9572.91
    objective_true: 8628.28
    objective_diff: -944.64
    objective_diff_pct: -9.87
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R460
    top_sensitivity_score: 0.364
    total_binding_change: 51
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 32.43
    overall_diagnosis: P_E_hat has the largest systematic bias (-32.01) and is the main trigger of constraint sensitivity
    top1_constraint: R460
    top1_sensitivity: 0.363776
    top1_binding_change: -1
    top1_dual_max_change: 0.94412
    top2_constraint: R159
    top2_sensitivity: 0.36341
    top2_binding_change: 1
    top2_dual_max_change: 0.852528
    top3_constraint: R480
    top3_sensitivity: 0.362393
    top3_binding_change: 1
    top3_dual_max_change: 0.598304

  Period: 20250714
    objective_pred: 21276.3
    objective_true: 13690.3
    objective_diff: -7586
    objective_diff_pct: -35.65
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R708
    top_sensitivity_score: 0.4
    total_binding_change: 91
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 30.77
    overall_diagnosis: P_E_hat has the largest systematic bias (+1.48) and is the main trigger of constraint sensitivity
    top1_constraint: R708
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 116.999
    top2_constraint: R709
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 116.999
    top3_constraint: R710
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 116.999

  Period: 20250715
    objective_pred: 12009.5
    objective_true: 7101.67
    objective_diff: -4907.87
    objective_diff_pct: -40.87
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R115
    top_sensitivity_score: 0.362
    total_binding_change: 73
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 28.98
    overall_diagnosis: P_E_hat has the largest systematic bias (-10.06) and is the main trigger of constraint sensitivity
    top1_constraint: R115
    top1_sensitivity: 0.362293
    top1_binding_change: -1
    top1_dual_max_change: 0.573322
    top2_constraint: R143
    top2_sensitivity: 0.361823
    top2_binding_change: 1
    top2_dual_max_change: 0.455833
    top3_constraint: R430
    top3_sensitivity: 0.361823
    top3_binding_change: -1
    top3_dual_max_change: 0.455833

  Period: 20250716
    objective_pred: 18296.8
    objective_true: 16054.9
    objective_diff: -2241.9
    objective_diff_pct: -12.25
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R480
    top_sensitivity_score: 0.364
    total_binding_change: 54
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 23.41
    overall_diagnosis: P_E_hat has the largest systematic bias (-12.59) and is the main trigger of constraint sensitivity
    top1_constraint: R480
    top1_sensitivity: 0.364001
    top1_binding_change: 1
    top1_dual_max_change: 1.00014
    top2_constraint: R478
    top2_sensitivity: 0.361057
    top2_binding_change: 1
    top2_dual_max_change: 0.264303
    top3_constraint: R290
    top3_sensitivity: 0.361037
    top3_binding_change: 1
    top3_dual_max_change: 0.259167

  Period: 20250717
    objective_pred: 17775.9
    objective_true: 10808.8
    objective_diff: -6967.06
    objective_diff_pct: -39.19
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R708
    top_sensitivity_score: 0.4
    total_binding_change: 55
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 34.67
    overall_diagnosis: P_E_hat has the largest systematic bias (+2.26) and is the main trigger of constraint sensitivity
    top1_constraint: R708
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 131.575
    top2_constraint: R709
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 131.575
    top3_constraint: R710
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 131.575

  Period: 20250718
    objective_pred: 15392.8
    objective_true: 14607.9
    objective_diff: -784.9
    objective_diff_pct: -5.1
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R498
    top_sensitivity_score: 0.361
    total_binding_change: 49
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 30.4
    overall_diagnosis: P_E_hat has the largest systematic bias (-26.88) and is the main trigger of constraint sensitivity
    top1_constraint: R498
    top1_sensitivity: 0.360977
    top1_binding_change: 1
    top1_dual_max_change: 0.244167
    top2_constraint: R157
    top2_sensitivity: 0.360977
    top2_binding_change: -1
    top2_dual_max_change: 0.244167
    top3_constraint: R497
    top3_sensitivity: 0.360673
    top3_binding_change: 1
    top3_dual_max_change: 0.168333

  Period: 20250719
    objective_pred: 10335.5
    objective_true: 9679.59
    objective_diff: -655.87
    objective_diff_pct: -6.35
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R158
    top_sensitivity_score: 0.374
    total_binding_change: 59
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 32.82
    overall_diagnosis: P_E_hat has the largest systematic bias (-32.82) and is the main trigger of constraint sensitivity
    top1_constraint: R158
    top1_sensitivity: 0.373587
    top1_binding_change: 1
    top1_dual_max_change: 3.39667
    top2_constraint: R138
    top2_sensitivity: 0.367622
    top2_binding_change: 1
    top2_dual_max_change: 1.90556
    top3_constraint: R470
    top3_sensitivity: 0.363862
    top3_binding_change: -1
    top3_dual_max_change: 0.965534

  Period: 20250720
    objective_pred: 8680.43
    objective_true: 9750.15
    objective_diff: 1069.73
    objective_diff_pct: 12.32
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R153
    top_sensitivity_score: 0.362
    total_binding_change: 77
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 29.09
    overall_diagnosis: P_E_hat has the largest systematic bias (-28.65) and is the main trigger of constraint sensitivity
    top1_constraint: R153
    top1_sensitivity: 0.362343
    top1_binding_change: 1
    top1_dual_max_change: 0.585833
    top2_constraint: R478
    top2_sensitivity: 0.362343
    top2_binding_change: -1
    top2_dual_max_change: 0.585833
    top3_constraint: R460
    top3_sensitivity: 0.360861
    top3_binding_change: 1
    top3_dual_max_change: 0.21523

  Period: 20250721
    objective_pred: 8046.68
    objective_true: 8424.5
    objective_diff: 377.83
    objective_diff_pct: 4.7
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R148
    top_sensitivity_score: 0.371
    total_binding_change: 88
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 23
    overall_diagnosis: P_E_hat has the largest systematic bias (-19.26) and is the main trigger of constraint sensitivity
    top1_constraint: R148
    top1_sensitivity: 0.370815
    top1_binding_change: 1
    top1_dual_max_change: 2.7037
    top2_constraint: R144
    top2_sensitivity: 0.370698
    top2_binding_change: 1
    top2_dual_max_change: 2.67453
    top3_constraint: R150
    top3_sensitivity: 0.369814
    top3_binding_change: 1
    top3_dual_max_change: 2.45354

  Period: 20250722
    objective_pred: 5851.67
    objective_true: 7459.06
    objective_diff: 1607.39
    objective_diff_pct: 27.47
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R440
    top_sensitivity_score: 0.365
    total_binding_change: 82
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 21.58
    overall_diagnosis: P_E_hat has the largest systematic bias (-19.02) and is the main trigger of constraint sensitivity
    top1_constraint: R440
    top1_sensitivity: 0.364696
    top1_binding_change: -1
    top1_dual_max_change: 1.17411
    top2_constraint: R151
    top2_sensitivity: 0.36436
    top2_binding_change: 1
    top2_dual_max_change: 1.09
    top3_constraint: R470
    top3_sensitivity: 0.36436
    top3_binding_change: -1
    top3_dual_max_change: 1.09

  Period: 20250723
    objective_pred: 10304.3
    objective_true: 9811.58
    objective_diff: -492.75
    objective_diff_pct: -4.78
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R430
    top_sensitivity_score: 0.364
    total_binding_change: 81
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 22.95
    overall_diagnosis: P_E_hat has the largest systematic bias (-21.09) and is the main trigger of constraint sensitivity
    top1_constraint: R430
    top1_sensitivity: 0.36391
    top1_binding_change: 1
    top1_dual_max_change: 0.9775
    top2_constraint: R143
    top2_sensitivity: 0.36391
    top2_binding_change: -1
    top2_dual_max_change: 0.9775
    top3_constraint: R149
    top3_sensitivity: 0.363827
    top3_binding_change: 1
    top3_dual_max_change: 0.956662

  Period: 20250724
    objective_pred: 15064.3
    objective_true: 16344.4
    objective_diff: 1280.09
    objective_diff_pct: 8.5
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R159
    top_sensitivity_score: 0.37
    total_binding_change: 85
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 25.9
    overall_diagnosis: P_E_hat has the largest systematic bias (-25.04) and is the main trigger of constraint sensitivity
    top1_constraint: R159
    top1_sensitivity: 0.370133
    top1_binding_change: 1
    top1_dual_max_change: 2.53314
    top2_constraint: R489
    top2_sensitivity: 0.36515
    top2_binding_change: 1
    top2_dual_max_change: 1.28748
    top3_constraint: R450
    top3_sensitivity: 0.36484
    top3_binding_change: -1
    top3_dual_max_change: 1.21

  Period: 20250725
    objective_pred: 10430.4
    objective_true: 9851.25
    objective_diff: -579.1
    objective_diff_pct: -5.55
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R163
    top_sensitivity_score: 0.371
    total_binding_change: 84
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 29.34
    overall_diagnosis: P_E_hat has the largest systematic bias (-24.23) and is the main trigger of constraint sensitivity
    top1_constraint: R163
    top1_sensitivity: 0.371003
    top1_binding_change: 1
    top1_dual_max_change: 2.75083
    top2_constraint: R530
    top2_sensitivity: 0.371003
    top2_binding_change: -1
    top2_dual_max_change: 2.75083
    top3_constraint: R400
    top3_sensitivity: 0.364427
    top3_binding_change: 1
    top3_dual_max_change: 1.10667

  Period: 20250726
    objective_pred: 2975.06
    objective_true: 2426.34
    objective_diff: -548.71
    objective_diff_pct: -18.44
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R460
    top_sensitivity_score: 0.362
    total_binding_change: 49
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 18.92
    overall_diagnosis: P_E_hat has the largest systematic bias (-17.27) and is the main trigger of constraint sensitivity
    top1_constraint: R460
    top1_sensitivity: 0.361964
    top1_binding_change: -1
    top1_dual_max_change: 0.490956
    top2_constraint: R462
    top2_sensitivity: 0.360669
    top2_binding_change: -1
    top2_dual_max_change: 0.167153
    top3_constraint: R458
    top3_sensitivity: 0.36066
    top3_binding_change: -1
    top3_dual_max_change: 0.165123

  Period: 20250727
    objective_pred: 7417.03
    objective_true: 3635.2
    objective_diff: -3781.82
    objective_diff_pct: -50.99
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R163
    top_sensitivity_score: 0.363
    total_binding_change: 68
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 20.36
    overall_diagnosis: P_E_hat has the largest systematic bias (-19.46) and is the main trigger of constraint sensitivity
    top1_constraint: R163
    top1_sensitivity: 0.362767
    top1_binding_change: 1
    top1_dual_max_change: 0.691667
    top2_constraint: R530
    top2_sensitivity: 0.362767
    top2_binding_change: -1
    top2_dual_max_change: 0.691667
    top3_constraint: R450
    top3_sensitivity: 0.36181
    top3_binding_change: -1
    top3_dual_max_change: 0.4525

  Period: 20250728
    objective_pred: 14887.9
    objective_true: 10761
    objective_diff: -4126.9
    objective_diff_pct: -27.72
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R149
    top_sensitivity_score: 0.363
    total_binding_change: 55
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 27.2
    overall_diagnosis: P_E_hat has the largest systematic bias (-19.17) and is the main trigger of constraint sensitivity
    top1_constraint: R149
    top1_sensitivity: 0.362539
    top1_binding_change: 1
    top1_dual_max_change: 0.634845
    top2_constraint: R157
    top2_sensitivity: 0.36237
    top2_binding_change: 1
    top2_dual_max_change: 0.592613
    top3_constraint: R459
    top3_sensitivity: 0.361123
    top3_binding_change: -1
    top3_dual_max_change: 0.280833

  Period: 20250729
    objective_pred: 29780.7
    objective_true: 23016.2
    objective_diff: -6764.45
    objective_diff_pct: -22.71
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: R25
    top_sensitivity_score: 0.478
    total_binding_change: 69
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 50.82
    overall_diagnosis: P_E_hat has the largest systematic bias (-4.05) and is the main trigger of constraint sensitivity
    top1_constraint: R25
    top1_sensitivity: 0.477775
    top1_binding_change: -1
    top1_dual_max_change: 29.4437
    top2_constraint: R684
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 112.488
    top3_constraint: R708
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 129.776

  Period: 20250730
    objective_pred: 17997
    objective_true: 12117.3
    objective_diff: -5879.7
    objective_diff_pct: -32.67
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R163
    top_sensitivity_score: 0.371
    total_binding_change: 78
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 28.76
    overall_diagnosis: P_E_hat has the largest systematic bias (-9.89) and is the main trigger of constraint sensitivity
    top1_constraint: R163
    top1_sensitivity: 0.371381
    top1_binding_change: 1
    top1_dual_max_change: 2.84537
    top2_constraint: R151
    top2_sensitivity: 0.367427
    top2_binding_change: 1
    top2_dual_max_change: 1.85673
    top3_constraint: R468
    top3_sensitivity: 0.36571
    top3_binding_change: -1
    top3_dual_max_change: 1.4275

  Period: 20250731
    objective_pred: 23262.5
    objective_true: 17629.7
    objective_diff: -5632.84
    objective_diff_pct: -24.21
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R711
    top_sensitivity_score: 0.4
    total_binding_change: 82
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 39.22
    overall_diagnosis: P_E_hat has the largest systematic bias (-1.84) and is the main trigger of constraint sensitivity
    top1_constraint: R711
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 118.953
    top2_constraint: R712
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 118.953
    top3_constraint: R713
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 101.071

[Detailed Attribution Reports for Top 6 Objective-Impact Periods]

------------------------------------------------------------
Detailed Attribution Report for Period 20250703 (|objective_diff|=10,445.64)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 31,028.33
  Actual scenario: 20,582.68
  Difference: -10,445.64 (-33.7%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R708
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=213.01, mean=213.01
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 213.0, indicating that forecast error materially changed the marginal value of this constraint

  [2] R709
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=213.01, mean=213.01
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 213.0, indicating that forecast error materially changed the marginal value of this constraint

  [3] R710
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=213.01, mean=213.01
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 213.0, indicating that forecast error materially changed the marginal value of this constraint

  [4] R711
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=213.01, mean=213.01
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 213.0, indicating that forecast error materially changed the marginal value of this constraint

  [5] R712
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=196.98, mean=196.98
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 197.0, indicating that forecast error materially changed the marginal value of this constraint

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 2.09
    Dominant constraint: R708 (contribution 0.0%)

  P_c:
    Maximum change: 28.99, mean change: 1.71
    Dominant constraint: R708 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 1.08
    Dominant constraint: R708 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.10
    Dominant constraint: R708 (contribution 0.0%)

  E:
    Maximum change: 26.90, mean change: 2.01
    Dominant constraint: R708 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 58 of 58 suggestions

  🟢 [LOW] R708 (sensitivity=0.400)
    Evidence: Maximum dual change is 213.0, mean dual change is 213.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R708 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R709 (sensitivity=0.400)
    Evidence: Maximum dual change is 213.0, mean dual change is 213.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R709 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R710 (sensitivity=0.400)
    Evidence: Maximum dual change is 213.0, mean dual change is 213.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R710 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R711 (sensitivity=0.400)
    Evidence: Maximum dual change is 213.0, mean dual change is 213.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R711 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R712 (sensitivity=0.400)
    Evidence: Maximum dual change is 197.0, mean dual change is 197.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R712 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R713 (sensitivity=0.400)
    Evidence: Maximum dual change is 195.8, mean dual change is 195.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R713 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R714 (sensitivity=0.400)
    Evidence: Maximum dual change is 170.3, mean dual change is 170.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R714 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R715 (sensitivity=0.365)
    Evidence: Maximum dual change is 91.4, mean dual change is 91.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R715 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R260 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R260 moderately to leave buffer against forecast error

  🟢 [LOW] R109 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R109 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R258 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R258 moderately to leave buffer against forecast error

  🟢 [LOW] R105 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R105 moderately to leave buffer against forecast error

  🟢 [LOW] R238 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R238 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R149 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R149 moderately to leave buffer against forecast error

  🟢 [LOW] R457 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R457 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R257 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R257 moderately to leave buffer against forecast error

  🟢 [LOW] R459 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R459 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R237 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R237 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R259 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R259 moderately to leave buffer against forecast error

  🟢 [LOW] R432 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R432 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R522 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R522 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R239 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R239 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R163 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R163 moderately to leave buffer against forecast error

  🟢 [LOW] R531 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R531 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R113 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R113 moderately to leave buffer against forecast error

  🟢 [LOW] R2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R2 moderately to leave buffer against forecast error

  🟢 [LOW] R23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R23 moderately to leave buffer against forecast error

  🟢 [LOW] R261 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R261 moderately to leave buffer against forecast error

  🟢 [LOW] R4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R4 moderately to leave buffer against forecast error

  🟢 [LOW] R435 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R435 moderately to leave buffer against forecast error

  🟢 [LOW] R44 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R44 moderately to leave buffer against forecast error

  🟢 [LOW] R485 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R485 moderately to leave buffer against forecast error

  🟢 [LOW] R525 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R525 moderately to leave buffer against forecast error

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

  🟢 [LOW] R77 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R77 moderately to leave buffer against forecast error

  🟢 [LOW] R22 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R22 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R3 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R3 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R5 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R5 to prevent forecast error from causing the constraint to be overlooked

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

  🟢 [LOW] R72 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R72 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R45 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R45 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R241 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R241 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R461 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R461 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R641 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R641 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R411 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R411 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R421 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R421 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R541 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R541 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R551 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R551 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R601 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R601 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R611 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R611 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R631 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R631 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R401 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (+19.89) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250707 (|objective_diff|=7,723.94)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 17,287.34
  Actual scenario: 9,563.39
  Difference: -7,723.94 (-44.7%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R708
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=116.69, mean=116.69
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 116.7, indicating that forecast error materially changed the marginal value of this constraint

  [2] R709
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=116.69, mean=116.69
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 116.7, indicating that forecast error materially changed the marginal value of this constraint

  [3] R710
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=116.69, mean=116.69
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 116.7, indicating that forecast error materially changed the marginal value of this constraint

  [4] R711
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=116.69, mean=116.69
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 116.7, indicating that forecast error materially changed the marginal value of this constraint

  [5] R712
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=109.02, mean=109.02
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 109.0, indicating that forecast error materially changed the marginal value of this constraint

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 2.09
    Dominant constraint: R708 (contribution 0.0%)

  P_c:
    Maximum change: 50.00, mean change: 6.13
    Dominant constraint: R708 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 0.55
    Dominant constraint: R708 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.15
    Dominant constraint: R708 (contribution 0.0%)

  E:
    Maximum change: 45.00, mean change: 9.35
    Dominant constraint: R708 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 83 of 83 suggestions

  🟢 [LOW] R708 (sensitivity=0.400)
    Evidence: Maximum dual change is 116.7, mean dual change is 116.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R708 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R709 (sensitivity=0.400)
    Evidence: Maximum dual change is 116.7, mean dual change is 116.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R709 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R710 (sensitivity=0.400)
    Evidence: Maximum dual change is 116.7, mean dual change is 116.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R710 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R711 (sensitivity=0.400)
    Evidence: Maximum dual change is 116.7, mean dual change is 116.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R711 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R712 (sensitivity=0.400)
    Evidence: Maximum dual change is 109.0, mean dual change is 109.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R712 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R430 (sensitivity=0.364)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R430 moderately to leave buffer against forecast error

  🟢 [LOW] R143 (sensitivity=0.364)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R143 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R400 (sensitivity=0.364)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R400 moderately to leave buffer against forecast error

  🟢 [LOW] R137 (sensitivity=0.364)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R137 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R428 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R428 moderately to leave buffer against forecast error

  🟢 [LOW] R157 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R157 moderately to leave buffer against forecast error

  🟢 [LOW] R500 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R500 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R159 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R159 moderately to leave buffer against forecast error

  🟢 [LOW] R107 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R107 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R145 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R145 moderately to leave buffer against forecast error

  🟢 [LOW] R105 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R105 moderately to leave buffer against forecast error

  🟢 [LOW] R240 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R240 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R440 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R440 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R427 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R427 moderately to leave buffer against forecast error

  🟢 [LOW] R258 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R258 moderately to leave buffer against forecast error

  🟢 [LOW] R109 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R109 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R508 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R508 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R248 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R248 moderately to leave buffer against forecast error

  🟢 [LOW] R247 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R247 moderately to leave buffer against forecast error

  🟢 [LOW] R507 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R507 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R509 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R509 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R257 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R257 moderately to leave buffer against forecast error

  🟢 [LOW] R238 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R238 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R498 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R498 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R499 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R499 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R429 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R429 moderately to leave buffer against forecast error

  🟢 [LOW] R398 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R398 moderately to leave buffer against forecast error

  🟢 [LOW] R249 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R249 moderately to leave buffer against forecast error

  🟢 [LOW] R237 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R237 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R497 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R497 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R437 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R437 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R259 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R259 moderately to leave buffer against forecast error

  🟢 [LOW] R399 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R399 moderately to leave buffer against forecast error

  🟢 [LOW] R439 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R439 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R239 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R239 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R111 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R111 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R397 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R397 moderately to leave buffer against forecast error

  🟢 [LOW] R431 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R431 moderately to leave buffer against forecast error

  🟢 [LOW] R26 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R26 moderately to leave buffer against forecast error

  🟢 [LOW] R261 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R261 moderately to leave buffer against forecast error

  🟢 [LOW] R291 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R291 moderately to leave buffer against forecast error

  🟢 [LOW] R45 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R45 moderately to leave buffer against forecast error

  🟢 [LOW] R50 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R50 moderately to leave buffer against forecast error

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

  🟢 [LOW] R68 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R68 moderately to leave buffer against forecast error

  🟢 [LOW] R77 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R77 moderately to leave buffer against forecast error

  🟢 [LOW] R79 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R79 moderately to leave buffer against forecast error

  🟢 [LOW] R9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R9 moderately to leave buffer against forecast error

  🟢 [LOW] R241 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R241 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R44 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R44 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R51 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R51 to prevent forecast error from causing the constraint to be overlooked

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

  🟢 [LOW] R78 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R78 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R27 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R27 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R69 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R69 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R71 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R71 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R41 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R41 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R501 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R501 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R511 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R511 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R641 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R641 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R611 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R611 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R331 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R331 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R531 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R531 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R541 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R541 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R551 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R551 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R601 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R601 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R631 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R631 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R251 (sensitivity=0.300)

  🟢 [LOW] R271 (sensitivity=0.300)

  🟢 [LOW] R401 (sensitivity=0.300)

  🟢 [LOW] R521 (sensitivity=0.300)

  🟢 [LOW] R61 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-3.89) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250704 (|objective_diff|=7,699.59)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 22,758.91
  Actual scenario: 15,059.32
  Difference: -7,699.59 (-33.8%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R185
      Sensitivity score: 0.393 | Priority: LOW
      Dual change: max=8.18, mean=8.18
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [2] R150
      Sensitivity score: 0.366 | Priority: LOW
      Dual change: max=1.56, mean=1.56
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [3] R154
      Sensitivity score: 0.365 | Priority: LOW
      Dual change: max=1.29, mean=1.29
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [4] R148
      Sensitivity score: 0.363 | Priority: LOW
      Dual change: max=0.83, mean=0.83
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [5] R147
      Sensitivity score: 0.363 | Priority: LOW
      Dual change: max=0.73, mean=0.73
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 5.83
    Dominant constraint: R708 (contribution 5.6%)

  P_c:
    Maximum change: 49.97, mean change: 6.30
    Dominant constraint: R185 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 2.82
    Dominant constraint: R708 (contribution 5.6%)

  u:
    Maximum change: 1.00, mean change: 0.21
    Dominant constraint: R708 (contribution 5.6%)

  E:
    Maximum change: 31.88, mean change: 9.20
    Dominant constraint: R708 (contribution 5.6%)

[Improvement Suggestions]
  Showing top 130 of 130 suggestions

  🟢 [LOW] R185 (sensitivity=0.393)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R185 moderately to leave buffer against forecast error

  🟢 [LOW] R150 (sensitivity=0.366)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R150 moderately to leave buffer against forecast error

  🟢 [LOW] R154 (sensitivity=0.365)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R154 moderately to leave buffer against forecast error

  🟢 [LOW] R148 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R148 moderately to leave buffer against forecast error

  🟢 [LOW] R147 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R147 moderately to leave buffer against forecast error

  🟢 [LOW] R440 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R440 moderately to leave buffer against forecast error

  🟢 [LOW] R640 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R640 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R146 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R146 moderately to leave buffer against forecast error

  🟢 [LOW] R153 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R153 moderately to leave buffer against forecast error

  🟢 [LOW] R480 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R480 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R280 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R280 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R278 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R278 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R157 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R157 moderately to leave buffer against forecast error

  🟢 [LOW] R478 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R478 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R498 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R498 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R499 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R499 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R479 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R479 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R412 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R412 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R151 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R151 moderately to leave buffer against forecast error

  🟢 [LOW] R277 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R277 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R448 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R448 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R497 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R497 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R477 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R477 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R149 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R149 moderately to leave buffer against forecast error

  🟢 [LOW] R438 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R438 moderately to leave buffer against forecast error

  🟢 [LOW] R457 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R457 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R437 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R437 moderately to leave buffer against forecast error

  🟢 [LOW] R439 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R439 moderately to leave buffer against forecast error

  🟢 [LOW] R638 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R638 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R449 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R449 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R512 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R512 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R279 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R279 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R447 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R447 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R300 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R300 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R502 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R502 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R492 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R492 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R432 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R432 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R1 moderately to leave buffer against forecast error

  🟢 [LOW] R17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R17 moderately to leave buffer against forecast error

  🟢 [LOW] R18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R18 moderately to leave buffer against forecast error

  🟢 [LOW] R271 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R271 moderately to leave buffer against forecast error

  🟢 [LOW] R30 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R30 moderately to leave buffer against forecast error

  🟢 [LOW] R33 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R33 moderately to leave buffer against forecast error

  🟢 [LOW] R343 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R343 moderately to leave buffer against forecast error

  🟢 [LOW] R344 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R344 moderately to leave buffer against forecast error

  🟢 [LOW] R345 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R345 moderately to leave buffer against forecast error

  🟢 [LOW] R346 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R346 moderately to leave buffer against forecast error

  🟢 [LOW] R35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R35 moderately to leave buffer against forecast error

  🟢 [LOW] R371 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R371 moderately to leave buffer against forecast error

  🟢 [LOW] R415 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R415 moderately to leave buffer against forecast error

  🟢 [LOW] R42 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R42 moderately to leave buffer against forecast error

  🟢 [LOW] R435 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R435 moderately to leave buffer against forecast error

  🟢 [LOW] R445 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R445 moderately to leave buffer against forecast error

  🟢 [LOW] R455 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R455 moderately to leave buffer against forecast error

  🟢 [LOW] R465 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R465 moderately to leave buffer against forecast error

  🟢 [LOW] R485 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R485 moderately to leave buffer against forecast error

  🟢 [LOW] R495 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R495 moderately to leave buffer against forecast error

  🟢 [LOW] R505 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R505 moderately to leave buffer against forecast error

  🟢 [LOW] R515 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R515 moderately to leave buffer against forecast error

  🟢 [LOW] R57 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R57 moderately to leave buffer against forecast error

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

  🟢 [LOW] R72 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R72 moderately to leave buffer against forecast error

  🟢 [LOW] R77 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R77 moderately to leave buffer against forecast error

  🟢 [LOW] R79 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R79 moderately to leave buffer against forecast error

  🟢 [LOW] R81 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R81 moderately to leave buffer against forecast error

  🟢 [LOW] R89 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R89 moderately to leave buffer against forecast error

  🟢 [LOW] R91 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R91 moderately to leave buffer against forecast error

  🟢 [LOW] R19 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R19 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R32 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R32 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R34 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R34 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R43 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R43 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R613 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R613 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R614 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R614 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R615 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R615 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R616 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R616 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R73 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R73 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R78 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R78 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R80 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R80 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R84 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R84 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R451 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R451 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R47 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R47 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R28 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R28 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R333 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R333 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R334 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R334 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R335 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R335 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R336 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R336 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R0 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R0 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R461 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R461 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R471 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R471 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R421 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R421 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R90 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R90 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R607 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R607 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R611 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R611 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R241 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R241 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R251 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R251 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R331 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R331 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R531 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R531 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R541 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R541 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R551 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R551 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R631 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R631 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R671 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R671 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R708 (sensitivity=0.358)
    Evidence: Maximum dual change is 89.4, mean dual change is 89.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R708 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R709 (sensitivity=0.358)
    Evidence: Maximum dual change is 89.4, mean dual change is 89.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R709 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R710 (sensitivity=0.358)
    Evidence: Maximum dual change is 89.4, mean dual change is 89.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R710 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R711 (sensitivity=0.358)
    Evidence: Maximum dual change is 89.4, mean dual change is 89.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R711 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R712 (sensitivity=0.358)
    Evidence: Maximum dual change is 89.4, mean dual change is 89.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R712 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R705 (sensitivity=0.337)
    Evidence: Maximum dual change is 84.1, mean dual change is 84.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R705 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R713 (sensitivity=0.333)
    Evidence: Maximum dual change is 83.2, mean dual change is 83.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R713 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R714 (sensitivity=0.333)
    Evidence: Maximum dual change is 83.2, mean dual change is 83.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R714 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R141 (sensitivity=0.300)

  🟢 [LOW] R159 (sensitivity=0.300)

  🟢 [LOW] R161 (sensitivity=0.300)

  🟢 [LOW] R193 (sensitivity=0.300)

  🟢 [LOW] R194 (sensitivity=0.300)

  🟢 [LOW] R195 (sensitivity=0.300)

  🟢 [LOW] R196 (sensitivity=0.300)

  🟢 [LOW] R430 (sensitivity=0.300)

  🟢 [LOW] R441 (sensitivity=0.300)

  🟢 [LOW] R563 (sensitivity=0.300)

  🟢 [LOW] R564 (sensitivity=0.300)

  🟢 [LOW] R565 (sensitivity=0.300)

  🟢 [LOW] R566 (sensitivity=0.300)

  🟢 [LOW] R643 (sensitivity=0.300)

  🟢 [LOW] R644 (sensitivity=0.300)

  🟢 [LOW] R645 (sensitivity=0.300)

  🟢 [LOW] R646 (sensitivity=0.300)

  🟢 [LOW] R74 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-9.59) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250714 (|objective_diff|=7,586.00)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 21,276.29
  Actual scenario: 13,690.29
  Difference: -7,586.00 (-35.6%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R708
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=117.00, mean=117.00
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 117.0, indicating that forecast error materially changed the marginal value of this constraint

  [2] R709
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=117.00, mean=117.00
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 117.0, indicating that forecast error materially changed the marginal value of this constraint

  [3] R710
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=117.00, mean=117.00
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 117.0, indicating that forecast error materially changed the marginal value of this constraint

  [4] R711
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=117.00, mean=117.00
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 117.0, indicating that forecast error materially changed the marginal value of this constraint

  [5] R712
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=105.49, mean=105.49
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 105.5, indicating that forecast error materially changed the marginal value of this constraint

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 2.77
    Dominant constraint: R708 (contribution 0.0%)

  P_c:
    Maximum change: 50.00, mean change: 6.66
    Dominant constraint: R708 (contribution 7.5%)

  A:
    Maximum change: 50.00, mean change: 1.98
    Dominant constraint: R708 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.19
    Dominant constraint: R708 (contribution 0.0%)

  E:
    Maximum change: 27.27, mean change: 4.21
    Dominant constraint: R708 (contribution 7.5%)

[Improvement Suggestions]
  Showing top 110 of 110 suggestions

  🟢 [LOW] R708 (sensitivity=0.400)
    Evidence: Maximum dual change is 117.0, mean dual change is 117.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R708 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R709 (sensitivity=0.400)
    Evidence: Maximum dual change is 117.0, mean dual change is 117.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R709 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R710 (sensitivity=0.400)
    Evidence: Maximum dual change is 117.0, mean dual change is 117.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R710 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R711 (sensitivity=0.400)
    Evidence: Maximum dual change is 117.0, mean dual change is 117.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R711 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R712 (sensitivity=0.400)
    Evidence: Maximum dual change is 105.5, mean dual change is 105.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R712 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R510 (sensitivity=0.367)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R510 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R460 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R460 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R137 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R137 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R250 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R250 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R470 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R470 moderately to leave buffer against forecast error

  🟢 [LOW] R151 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R151 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R468 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R468 moderately to leave buffer against forecast error

  🟢 [LOW] R488 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R488 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R448 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R448 moderately to leave buffer against forecast error

  🟢 [LOW] R147 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R147 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R458 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R458 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R398 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R398 moderately to leave buffer against forecast error

  🟢 [LOW] R467 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R467 moderately to leave buffer against forecast error

  🟢 [LOW] R478 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R478 moderately to leave buffer against forecast error

  🟢 [LOW] R490 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R490 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R447 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R447 moderately to leave buffer against forecast error

  🟢 [LOW] R469 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R469 moderately to leave buffer against forecast error

  🟢 [LOW] R111 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R111 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R399 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R399 moderately to leave buffer against forecast error

  🟢 [LOW] R450 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R450 moderately to leave buffer against forecast error

  🟢 [LOW] R457 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R457 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R459 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R459 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R269 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R269 moderately to leave buffer against forecast error

  🟢 [LOW] R477 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R477 moderately to leave buffer against forecast error

  🟢 [LOW] R479 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R479 moderately to leave buffer against forecast error

  🟢 [LOW] R97 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R97 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R449 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R449 moderately to leave buffer against forecast error

  🟢 [LOW] R109 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R109 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R282 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R282 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R422 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R422 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R438 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R438 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R397 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R397 moderately to leave buffer against forecast error

  🟢 [LOW] R522 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R522 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R11 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R11 moderately to leave buffer against forecast error

  🟢 [LOW] R201 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R201 moderately to leave buffer against forecast error

  🟢 [LOW] R271 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R271 moderately to leave buffer against forecast error

  🟢 [LOW] R281 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R281 moderately to leave buffer against forecast error

  🟢 [LOW] R285 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R285 moderately to leave buffer against forecast error

  🟢 [LOW] R30 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R30 moderately to leave buffer against forecast error

  🟢 [LOW] R33 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R33 moderately to leave buffer against forecast error

  🟢 [LOW] R343 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R343 moderately to leave buffer against forecast error

  🟢 [LOW] R344 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R344 moderately to leave buffer against forecast error

  🟢 [LOW] R345 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R345 moderately to leave buffer against forecast error

  🟢 [LOW] R346 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R346 moderately to leave buffer against forecast error

  🟢 [LOW] R361 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R361 moderately to leave buffer against forecast error

  🟢 [LOW] R4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R4 moderately to leave buffer against forecast error

  🟢 [LOW] R425 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R425 moderately to leave buffer against forecast error

  🟢 [LOW] R451 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R451 moderately to leave buffer against forecast error

  🟢 [LOW] R471 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R471 moderately to leave buffer against forecast error

  🟢 [LOW] R525 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R525 moderately to leave buffer against forecast error

  🟢 [LOW] R53 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R53 moderately to leave buffer against forecast error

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

  🟢 [LOW] R6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R6 moderately to leave buffer against forecast error

  🟢 [LOW] R63 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R63 moderately to leave buffer against forecast error

  🟢 [LOW] R631 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R631 moderately to leave buffer against forecast error

  🟢 [LOW] R651 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R651 moderately to leave buffer against forecast error

  🟢 [LOW] R68 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R68 moderately to leave buffer against forecast error

  🟢 [LOW] R74 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R74 moderately to leave buffer against forecast error

  🟢 [LOW] R77 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R77 moderately to leave buffer against forecast error

  🟢 [LOW] R79 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R79 moderately to leave buffer against forecast error

  🟢 [LOW] R82 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R82 moderately to leave buffer against forecast error

  🟢 [LOW] R84 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R84 moderately to leave buffer against forecast error

  🟢 [LOW] R32 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R32 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R5 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R5 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R54 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R54 to prevent forecast error from causing the constraint to be overlooked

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

  🟢 [LOW] R72 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R72 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R78 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R78 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R69 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R69 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R83 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R83 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R85 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R85 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R28 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R28 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R333 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R333 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R334 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R334 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R335 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R335 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R336 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R336 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R76 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R76 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R411 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R411 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R431 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R431 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R621 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R621 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R541 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R541 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R551 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R551 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R607 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R607 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R611 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R611 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R117 (sensitivity=0.300)

  🟢 [LOW] R139 (sensitivity=0.300)

  🟢 [LOW] R141 (sensitivity=0.300)

  🟢 [LOW] R143 (sensitivity=0.300)

  🟢 [LOW] R163 (sensitivity=0.300)

  🟢 [LOW] R261 (sensitivity=0.300)

  🟢 [LOW] R401 (sensitivity=0.300)

  🟢 [LOW] R481 (sensitivity=0.300)

  🟢 [LOW] R573 (sensitivity=0.300)

  🟢 [LOW] R574 (sensitivity=0.300)

  🟢 [LOW] R575 (sensitivity=0.300)

  🟢 [LOW] R576 (sensitivity=0.300)

  🟢 [LOW] R59 (sensitivity=0.300)

  🟢 [LOW] R601 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (+1.48) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250717 (|objective_diff|=6,967.06)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 17,775.89
  Actual scenario: 10,808.82
  Difference: -6,967.06 (-39.2%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R708
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=131.57, mean=131.57
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 131.6, indicating that forecast error materially changed the marginal value of this constraint

  [2] R709
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=131.57, mean=131.57
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 131.6, indicating that forecast error materially changed the marginal value of this constraint

  [3] R710
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=131.57, mean=131.57
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 131.6, indicating that forecast error materially changed the marginal value of this constraint

  [4] R711
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=131.57, mean=131.57
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 131.6, indicating that forecast error materially changed the marginal value of this constraint

  [5] R712
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=131.57, mean=131.57
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 131.6, indicating that forecast error materially changed the marginal value of this constraint

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 5.17
    Dominant constraint: R708 (contribution 0.0%)

  P_c:
    Maximum change: 50.00, mean change: 2.51
    Dominant constraint: R708 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 1.84
    Dominant constraint: R708 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.10
    Dominant constraint: R708 (contribution 0.0%)

  E:
    Maximum change: 44.90, mean change: 5.13
    Dominant constraint: R708 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 70 of 70 suggestions

  🟢 [LOW] R708 (sensitivity=0.400)
    Evidence: Maximum dual change is 131.6, mean dual change is 131.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R708 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R709 (sensitivity=0.400)
    Evidence: Maximum dual change is 131.6, mean dual change is 131.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R709 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R710 (sensitivity=0.400)
    Evidence: Maximum dual change is 131.6, mean dual change is 131.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R710 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R711 (sensitivity=0.400)
    Evidence: Maximum dual change is 131.6, mean dual change is 131.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R711 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R712 (sensitivity=0.400)
    Evidence: Maximum dual change is 131.6, mean dual change is 131.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R712 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R713 (sensitivity=0.368)
    Evidence: Maximum dual change is 92.1, mean dual change is 92.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R713 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R714 (sensitivity=0.368)
    Evidence: Maximum dual change is 92.1, mean dual change is 92.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R714 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R111 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R111 moderately to leave buffer against forecast error

  🟢 [LOW] R270 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R270 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R268 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R268 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R512 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R512 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R522 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R522 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R277 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R277 moderately to leave buffer against forecast error

  🟢 [LOW] R113 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R113 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R269 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R269 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R279 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R279 moderately to leave buffer against forecast error

  🟢 [LOW] R510 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R510 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R185 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R185 moderately to leave buffer against forecast error

  🟢 [LOW] R267 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R267 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R639 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R639 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R482 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R482 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R472 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R472 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R637 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R637 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R151 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R151 moderately to leave buffer against forecast error

  🟢 [LOW] R471 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R471 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R15 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R15 moderately to leave buffer against forecast error

  🟢 [LOW] R30 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R30 moderately to leave buffer against forecast error

  🟢 [LOW] R33 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R33 moderately to leave buffer against forecast error

  🟢 [LOW] R343 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R343 moderately to leave buffer against forecast error

  🟢 [LOW] R344 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R344 moderately to leave buffer against forecast error

  🟢 [LOW] R345 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R345 moderately to leave buffer against forecast error

  🟢 [LOW] R346 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R346 moderately to leave buffer against forecast error

  🟢 [LOW] R465 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R465 moderately to leave buffer against forecast error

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

  🟢 [LOW] R671 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R671 moderately to leave buffer against forecast error

  🟢 [LOW] R73 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R73 moderately to leave buffer against forecast error

  🟢 [LOW] R76 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R76 moderately to leave buffer against forecast error

  🟢 [LOW] R91 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R91 moderately to leave buffer against forecast error

  🟢 [LOW] R271 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R271 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R29 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R29 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R333 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R333 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R334 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R334 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R335 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R335 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R336 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R336 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R583 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R583 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R584 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R584 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R585 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R585 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R586 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R586 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R72 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R72 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R79 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R79 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R90 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R90 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R32 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R32 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R611 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R611 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R631 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R631 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R161 (sensitivity=0.300)

  🟢 [LOW] R163 (sensitivity=0.300)

  🟢 [LOW] R281 (sensitivity=0.300)

  🟢 [LOW] R353 (sensitivity=0.300)

  🟢 [LOW] R354 (sensitivity=0.300)

  🟢 [LOW] R355 (sensitivity=0.300)

  🟢 [LOW] R356 (sensitivity=0.300)

  🟢 [LOW] R63 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (+2.26) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250729 (|objective_diff|=6,764.45)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 29,780.67
  Actual scenario: 23,016.22
  Difference: -6,764.45 (-22.7%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R25
      Sensitivity score: 0.478 | Priority: MEDIUM
      Dual change: max=29.44, mean=29.44
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [2] R684
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=112.49, mean=112.49
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 112.5, indicating that forecast error materially changed the marginal value of this constraint

  [3] R708
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=129.78, mean=129.78
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 129.8, indicating that forecast error materially changed the marginal value of this constraint

  [4] R709
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=129.78, mean=129.78
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 129.8, indicating that forecast error materially changed the marginal value of this constraint

  [5] R710
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=129.78, mean=129.78
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 129.8, indicating that forecast error materially changed the marginal value of this constraint

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 2.98
    Dominant constraint: R25 (contribution 0.0%)

  P_c:
    Maximum change: 49.94, mean change: 3.64
    Dominant constraint: R25 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 1.76
    Dominant constraint: R25 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.15
    Dominant constraint: R25 (contribution 0.0%)

  E:
    Maximum change: 26.90, mean change: 2.85
    Dominant constraint: R25 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 85 of 85 suggestions

  🟡 [MEDIUM] R25 (sensitivity=0.478)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R25 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R684 (sensitivity=0.400)
    Evidence: Maximum dual change is 112.5, mean dual change is 112.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R684 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R708 (sensitivity=0.400)
    Evidence: Maximum dual change is 129.8, mean dual change is 129.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R708 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R709 (sensitivity=0.400)
    Evidence: Maximum dual change is 129.8, mean dual change is 129.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R709 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R710 (sensitivity=0.400)
    Evidence: Maximum dual change is 129.8, mean dual change is 129.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R710 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R711 (sensitivity=0.400)
    Evidence: Maximum dual change is 132.7, mean dual change is 132.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R711 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R712 (sensitivity=0.400)
    Evidence: Maximum dual change is 132.7, mean dual change is 132.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R712 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R713 (sensitivity=0.400)
    Evidence: Maximum dual change is 131.3, mean dual change is 131.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R713 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R154 (sensitivity=0.370)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R154 moderately to leave buffer against forecast error

  🟢 [LOW] R418 (sensitivity=0.364)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R418 moderately to leave buffer against forecast error

  🟢 [LOW] R640 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R640 moderately to leave buffer against forecast error

  🟢 [LOW] R185 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R185 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R260 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R260 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R158 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R158 moderately to leave buffer against forecast error

  🟢 [LOW] R238 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R238 moderately to leave buffer against forecast error

  🟢 [LOW] R105 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R105 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R237 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R237 moderately to leave buffer against forecast error

  🟢 [LOW] R638 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R638 moderately to leave buffer against forecast error

  🟢 [LOW] R239 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R239 moderately to leave buffer against forecast error

  🟢 [LOW] R258 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R258 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R111 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R111 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R107 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R107 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R149 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R149 moderately to leave buffer against forecast error

  🟢 [LOW] R257 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R257 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R259 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R259 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R442 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R442 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R637 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R637 moderately to leave buffer against forecast error

  🟢 [LOW] R639 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R639 moderately to leave buffer against forecast error

  🟢 [LOW] R512 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R512 moderately to leave buffer against forecast error

  🟢 [LOW] R272 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R272 moderately to leave buffer against forecast error

  🟢 [LOW] R472 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R472 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R492 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R492 moderately to leave buffer against forecast error

  🟢 [LOW] R112 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R112 moderately to leave buffer against forecast error

  🟢 [LOW] R13 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R13 moderately to leave buffer against forecast error

  🟢 [LOW] R156 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R156 moderately to leave buffer against forecast error

  🟢 [LOW] R160 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R160 moderately to leave buffer against forecast error

  🟢 [LOW] R24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R24 moderately to leave buffer against forecast error

  🟢 [LOW] R241 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R241 moderately to leave buffer against forecast error

  🟢 [LOW] R271 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R271 moderately to leave buffer against forecast error

  🟢 [LOW] R475 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R475 moderately to leave buffer against forecast error

  🟢 [LOW] R485 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R485 moderately to leave buffer against forecast error

  🟢 [LOW] R505 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R505 moderately to leave buffer against forecast error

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

  🟢 [LOW] R591 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R591 moderately to leave buffer against forecast error

  🟢 [LOW] R70 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R70 moderately to leave buffer against forecast error

  🟢 [LOW] R74 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R74 moderately to leave buffer against forecast error

  🟢 [LOW] R77 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R77 moderately to leave buffer against forecast error

  🟢 [LOW] R79 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R79 moderately to leave buffer against forecast error

  🟢 [LOW] R81 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R81 moderately to leave buffer against forecast error

  🟢 [LOW] R90 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R90 moderately to leave buffer against forecast error

  🟢 [LOW] R75 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R75 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R78 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R78 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R80 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R80 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R91 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R91 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R71 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R71 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R89 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R89 to prevent forecast error from causing the constraint to be overlooked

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

  🟢 [LOW] R72 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R72 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R461 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R461 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R491 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R491 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R511 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R511 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R281 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R281 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R291 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R291 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R501 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R501 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R521 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R521 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R531 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R531 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R541 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R541 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R551 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R551 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R611 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R611 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R661 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R661 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R714 (sensitivity=0.348)
    Evidence: Maximum dual change is 86.9, mean dual change is 86.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R714 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R705 (sensitivity=0.329)
    Evidence: Maximum dual change is 82.4, mean dual change is 82.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R705 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R704 (sensitivity=0.315)
    Evidence: Maximum dual change is 78.7, mean dual change is 78.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R704 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R153 (sensitivity=0.300)

  🟢 [LOW] R155 (sensitivity=0.300)

  🟢 [LOW] R159 (sensitivity=0.300)

  🟢 [LOW] R251 (sensitivity=0.300)

  🟢 [LOW] R471 (sensitivity=0.300)

  🟢 [LOW] R641 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-4.05) and is the main trigger of constraint sensitivity

[Top 150 Constraint Attribution Report Across Remaining Periods]
  Aggregated from 25 remaining periods; showing top 150 of 720 constraints by average sensitivity.

  [1] R515
    Average sensitivity: 0.259 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.720, slack_max_ratio=32696544.076, slack_mean_ratio=32696544.076
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [2] R541
    Average sensitivity: 0.245 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.680, slack_max_ratio=0.680, slack_mean_ratio=0.680
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [3] R53
    Average sensitivity: 0.233 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=9332049.121, slack_mean_ratio=9332049.121
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [4] R512
    Average sensitivity: 0.224 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.068, dual_mean=0.068, binding=0.600, slack_max_ratio=0.626, slack_mean_ratio=0.626
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [5] R511
    Average sensitivity: 0.219 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.001, dual_mean=0.001, binding=0.240, slack_max_ratio=1286.070, slack_mean_ratio=1286.070
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [6] R459
    Average sensitivity: 0.217 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.068, dual_mean=0.068, binding=0.480, slack_max_ratio=2592271.972, slack_mean_ratio=2592271.972
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [7] R457
    Average sensitivity: 0.215 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.064, dual_mean=0.064, binding=0.440, slack_max_ratio=1592272.012, slack_mean_ratio=1592272.012
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [8] R564
    Average sensitivity: 0.212 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=17314730.842, slack_mean_ratio=17314730.842
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [9] R565
    Average sensitivity: 0.212 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=17314730.842, slack_mean_ratio=17314730.842
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [10] R566
    Average sensitivity: 0.212 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=17314730.842, slack_mean_ratio=17314730.842
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [11] R461
    Average sensitivity: 0.210 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.240, slack_max_ratio=0.731, slack_mean_ratio=0.731
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [12] R705
    Average sensitivity: 0.210 | Max sensitivity: 0.355 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=52.378, dual_mean=52.378, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [13] R458
    Average sensitivity: 0.209 | Max sensitivity: 0.363 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.129, dual_mean=0.129, binding=0.480, slack_max_ratio=2592271.945, slack_mean_ratio=2592271.945
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [14] R521
    Average sensitivity: 0.209 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.160, slack_max_ratio=1285.295, slack_mean_ratio=1285.295
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [15] R563
    Average sensitivity: 0.200 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=17314730.761, slack_mean_ratio=17314730.761
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [16] R574
    Average sensitivity: 0.198 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=18000000.384, slack_mean_ratio=18000000.384
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [17] R575
    Average sensitivity: 0.198 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=18000000.384, slack_mean_ratio=18000000.384
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [18] R576
    Average sensitivity: 0.198 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=18000000.384, slack_mean_ratio=18000000.384
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [19] R421
    Average sensitivity: 0.197 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.320, slack_max_ratio=1872338.904, slack_mean_ratio=1872338.904
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [20] R554
    Average sensitivity: 0.196 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.440, slack_max_ratio=0.648, slack_mean_ratio=0.648
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [21] R555
    Average sensitivity: 0.196 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.440, slack_max_ratio=0.648, slack_mean_ratio=0.648
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [22] R556
    Average sensitivity: 0.196 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.440, slack_max_ratio=0.648, slack_mean_ratio=0.648
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [23] R505
    Average sensitivity: 0.195 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.520, slack_max_ratio=26000000.027, slack_mean_ratio=26000000.027
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [24] R704
    Average sensitivity: 0.195 | Max sensitivity: 0.317 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=48.700, dual_mean=48.700, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [25] R501
    Average sensitivity: 0.192 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.002, dual_mean=0.002, binding=0.400, slack_max_ratio=1279960.792, slack_mean_ratio=1279960.792
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [26] R401
    Average sensitivity: 0.192 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.200, slack_max_ratio=2001329.924, slack_mean_ratio=2001329.924
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [27] R431
    Average sensitivity: 0.190 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.200, slack_max_ratio=412603.705, slack_mean_ratio=412603.705
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [28] R531
    Average sensitivity: 0.190 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.360, slack_max_ratio=10.487, slack_mean_ratio=10.487
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [29] R161
    Average sensitivity: 0.188 | Max sensitivity: 0.370 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.111, dual_mean=0.111, binding=0.120, slack_max_ratio=5993589.283, slack_mean_ratio=5993589.283
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [30] R77
    Average sensitivity: 0.187 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.520, slack_max_ratio=25219177.554, slack_mean_ratio=25219177.554
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [31] R75
    Average sensitivity: 0.187 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.520, slack_max_ratio=24000000.040, slack_mean_ratio=24000000.040
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [32] R70
    Average sensitivity: 0.187 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.520, slack_max_ratio=14656274.708, slack_mean_ratio=14656274.708
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [33] R32
    Average sensitivity: 0.181 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.440, slack_max_ratio=9308060.350, slack_mean_ratio=9308060.350
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [34] R553
    Average sensitivity: 0.176 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=0.588, slack_mean_ratio=0.588
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [35] R502
    Average sensitivity: 0.173 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.038, dual_mean=0.038, binding=0.480, slack_max_ratio=2000000.440, slack_mean_ratio=2000000.440
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [36] R71
    Average sensitivity: 0.173 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.480, slack_max_ratio=0.480, slack_mean_ratio=0.480
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [37] R709
    Average sensitivity: 0.165 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=42.481, dual_mean=42.481, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [38] R481
    Average sensitivity: 0.165 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.001, dual_mean=0.001, binding=0.200, slack_max_ratio=0.623, slack_mean_ratio=0.623
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [39] R710
    Average sensitivity: 0.165 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=42.438, dual_mean=42.438, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [40] R708
    Average sensitivity: 0.164 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=42.161, dual_mean=42.161, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [41] R159
    Average sensitivity: 0.163 | Max sensitivity: 0.370 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.965, dual_mean=0.965, binding=0.240, slack_max_ratio=10031891.835, slack_mean_ratio=10031891.835
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [42] R641
    Average sensitivity: 0.162 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.240, slack_max_ratio=5139.173, slack_mean_ratio=5139.173
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [43] R137
    Average sensitivity: 0.159 | Max sensitivity: 0.364 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.166, dual_mean=0.166, binding=0.240, slack_max_ratio=5967889.691, slack_mean_ratio=5967889.691
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [44] R72
    Average sensitivity: 0.158 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.440, slack_max_ratio=1675523.303, slack_mean_ratio=1675523.303
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [45] R475
    Average sensitivity: 0.158 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.440, slack_max_ratio=22000000.000, slack_mean_ratio=22000000.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [46] R631
    Average sensitivity: 0.158 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.440, slack_max_ratio=6423.590, slack_mean_ratio=6423.590
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [47] R551
    Average sensitivity: 0.158 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.440, slack_max_ratio=1285.070, slack_mean_ratio=1285.070
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [48] R711
    Average sensitivity: 0.158 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=40.471, dual_mean=40.471, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [49] R460
    Average sensitivity: 0.157 | Max sensitivity: 0.364 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.356, dual_mean=0.356, binding=0.400, slack_max_ratio=3184543.347, slack_mean_ratio=3184543.347
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [50] R573
    Average sensitivity: 0.157 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.320, slack_max_ratio=14000000.307, slack_mean_ratio=14000000.307
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [51] R76
    Average sensitivity: 0.154 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.360, slack_max_ratio=4000000.445, slack_mean_ratio=4000000.445
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [52] R78
    Average sensitivity: 0.153 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=4000000.350, slack_mean_ratio=4000000.350
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [53] R143
    Average sensitivity: 0.152 | Max sensitivity: 0.364 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.240, dual_mean=0.240, binding=0.320, slack_max_ratio=6000003.729, slack_mean_ratio=6000003.729
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [54] R411
    Average sensitivity: 0.150 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.200, slack_max_ratio=1001305.875, slack_mean_ratio=1001305.875
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [55] R429
    Average sensitivity: 0.148 | Max sensitivity: 0.362 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.054, dual_mean=0.054, binding=0.360, slack_max_ratio=7567420.950, slack_mean_ratio=7567420.950
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [56] R45
    Average sensitivity: 0.145 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.240, slack_max_ratio=0.436, slack_mean_ratio=0.436
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [57] R49
    Average sensitivity: 0.145 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.280, slack_max_ratio=4626463.198, slack_mean_ratio=4626463.198
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [58] R81
    Average sensitivity: 0.144 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=9996146.190, slack_mean_ratio=9996146.190
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [59] R472
    Average sensitivity: 0.144 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.030, dual_mean=0.030, binding=0.400, slack_max_ratio=0.400, slack_mean_ratio=0.400
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [60] R79
    Average sensitivity: 0.144 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=13996146.110, slack_mean_ratio=13996146.110
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [61] R33
    Average sensitivity: 0.144 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=10000000.200, slack_mean_ratio=10000000.200
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [62] R73
    Average sensitivity: 0.144 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=6000000.280, slack_mean_ratio=6000000.280
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [63] R671
    Average sensitivity: 0.144 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=11562.070, slack_mean_ratio=11562.070
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [64] R141
    Average sensitivity: 0.144 | Max sensitivity: 0.367 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.242, dual_mean=0.242, binding=0.280, slack_max_ratio=8000001.835, slack_mean_ratio=8000001.835
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [65] R157
    Average sensitivity: 0.144 | Max sensitivity: 0.362 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.074, dual_mean=0.074, binding=0.320, slack_max_ratio=10052442.430, slack_mean_ratio=10052442.430
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [66] R271
    Average sensitivity: 0.143 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.001, dual_mean=0.001, binding=0.320, slack_max_ratio=2360830.736, slack_mean_ratio=2360830.736
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [67] R471
    Average sensitivity: 0.143 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.280, slack_max_ratio=400000.380, slack_mean_ratio=400000.380
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [68] R0
    Average sensitivity: 0.142 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.360, slack_max_ratio=12865814.532, slack_mean_ratio=12865814.532
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [69] R703
    Average sensitivity: 0.141 | Max sensitivity: 0.232 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=35.309, dual_mean=35.309, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [70] R611
    Average sensitivity: 0.139 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.320, slack_max_ratio=11562.350, slack_mean_ratio=11562.350
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [71] R706
    Average sensitivity: 0.139 | Max sensitivity: 0.309 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=34.695, dual_mean=34.695, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [72] R28
    Average sensitivity: 0.138 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.360, slack_max_ratio=7967092.979, slack_mean_ratio=7967092.979
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [73] R74
    Average sensitivity: 0.138 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.360, slack_max_ratio=5314730.633, slack_mean_ratio=5314730.633
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [74] R139
    Average sensitivity: 0.138 | Max sensitivity: 0.367 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.178, dual_mean=0.178, binding=0.280, slack_max_ratio=6046020.162, slack_mean_ratio=6046020.162
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [75] R5
    Average sensitivity: 0.137 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.360, slack_max_ratio=14000000.103, slack_mean_ratio=14000000.103
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [76] R702
    Average sensitivity: 0.134 | Max sensitivity: 0.252 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=33.533, dual_mean=33.533, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [77] R417
    Average sensitivity: 0.132 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.041, dual_mean=0.041, binding=0.240, slack_max_ratio=4637614.124, slack_mean_ratio=4637614.124
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [78] R149
    Average sensitivity: 0.131 | Max sensitivity: 0.364 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.401, dual_mean=0.401, binding=0.360, slack_max_ratio=15352128.056, slack_mean_ratio=15352128.056
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [79] R111
    Average sensitivity: 0.130 | Max sensitivity: 0.362 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.059, dual_mean=0.059, binding=0.360, slack_max_ratio=7985868.830, slack_mean_ratio=7985868.830
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [80] R1
    Average sensitivity: 0.130 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.360, slack_max_ratio=4000000.280, slack_mean_ratio=4000000.280
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [81] R4
    Average sensitivity: 0.130 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.360, slack_max_ratio=4000000.280, slack_mean_ratio=4000000.280
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [82] R465
    Average sensitivity: 0.130 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.360, slack_max_ratio=16000000.040, slack_mean_ratio=16000000.040
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [83] R335
    Average sensitivity: 0.129 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.200, slack_max_ratio=8000000.293, slack_mean_ratio=8000000.293
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [84] R712
    Average sensitivity: 0.129 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=33.019, dual_mean=33.019, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [85] R47
    Average sensitivity: 0.128 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.200, slack_max_ratio=2000000.745, slack_mean_ratio=2000000.745
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [86] R425
    Average sensitivity: 0.127 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.320, slack_max_ratio=16000000.058, slack_mean_ratio=16000000.058
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [87] R621
    Average sensitivity: 0.127 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.320, slack_max_ratio=23124.321, slack_mean_ratio=23124.321
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [88] R30
    Average sensitivity: 0.127 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.320, slack_max_ratio=2838506.076, slack_mean_ratio=2838506.076
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [89] R153
    Average sensitivity: 0.125 | Max sensitivity: 0.362 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.183, dual_mean=0.183, binding=0.240, slack_max_ratio=11889520.533, slack_mean_ratio=11889520.533
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [90] R427
    Average sensitivity: 0.124 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.035, dual_mean=0.035, binding=0.240, slack_max_ratio=6477391.870, slack_mean_ratio=6477391.870
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [91] R281
    Average sensitivity: 0.124 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.280, slack_max_ratio=1363384.543, slack_mean_ratio=1363384.543
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [92] R428
    Average sensitivity: 0.120 | Max sensitivity: 0.363 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.099, dual_mean=0.099, binding=0.320, slack_max_ratio=8459344.143, slack_mean_ratio=8459344.143
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [93] R491
    Average sensitivity: 0.118 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.003, dual_mean=0.003, binding=0.200, slack_max_ratio=1000000.314, slack_mean_ratio=1000000.314
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [94] R701
    Average sensitivity: 0.118 | Max sensitivity: 0.232 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=29.445, dual_mean=29.445, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [95] R35
    Average sensitivity: 0.118 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.320, slack_max_ratio=12000000.088, slack_mean_ratio=12000000.088
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [96] R479
    Average sensitivity: 0.117 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.038, dual_mean=0.038, binding=0.240, slack_max_ratio=2000000.335, slack_mean_ratio=2000000.335
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [97] R41
    Average sensitivity: 0.117 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.200, slack_max_ratio=4000000.269, slack_mean_ratio=4000000.269
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [98] R163
    Average sensitivity: 0.116 | Max sensitivity: 0.371 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.252, dual_mean=0.252, binding=0.120, slack_max_ratio=5993581.959, slack_mean_ratio=5993581.959
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [99] R482
    Average sensitivity: 0.115 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.038, dual_mean=0.038, binding=0.320, slack_max_ratio=0.320, slack_mean_ratio=0.320
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [100] R422
    Average sensitivity: 0.115 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.034, dual_mean=0.034, binding=0.320, slack_max_ratio=0.320, slack_mean_ratio=0.320
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [101] R492
    Average sensitivity: 0.115 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.018, dual_mean=0.018, binding=0.320, slack_max_ratio=0.320, slack_mean_ratio=0.320
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [102] R485
    Average sensitivity: 0.115 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.320, slack_max_ratio=15696664.814, slack_mean_ratio=15696664.814
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [103] R495
    Average sensitivity: 0.115 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.320, slack_max_ratio=14277020.567, slack_mean_ratio=14277020.567
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [104] R29
    Average sensitivity: 0.115 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.320, slack_max_ratio=4000000.240, slack_mean_ratio=4000000.240
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [105] R661
    Average sensitivity: 0.115 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.320, slack_max_ratio=3854.210, slack_mean_ratio=3854.210
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [106] R601
    Average sensitivity: 0.115 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.320, slack_max_ratio=17985.540, slack_mean_ratio=17985.540
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [107] R477
    Average sensitivity: 0.115 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.040, dual_mean=0.040, binding=0.200, slack_max_ratio=0.455, slack_mean_ratio=0.455
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [108] R700
    Average sensitivity: 0.114 | Max sensitivity: 0.232 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=28.449, dual_mean=28.449, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [109] R713
    Average sensitivity: 0.113 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=28.211, dual_mean=28.211, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [110] R345
    Average sensitivity: 0.111 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.240, slack_max_ratio=1022426.049, slack_mean_ratio=1022426.049
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [111] R63
    Average sensitivity: 0.111 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.160, slack_max_ratio=4198173.931, slack_mean_ratio=4198173.931
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [112] R707
    Average sensitivity: 0.109 | Max sensitivity: 0.271 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=27.306, dual_mean=27.306, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [113] R437
    Average sensitivity: 0.109 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.020, dual_mean=0.020, binding=0.200, slack_max_ratio=666666.988, slack_mean_ratio=666666.988
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [114] R440
    Average sensitivity: 0.109 | Max sensitivity: 0.365 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.218, dual_mean=0.218, binding=0.280, slack_max_ratio=2754782.407, slack_mean_ratio=2754782.407
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [115] R698
    Average sensitivity: 0.108 | Max sensitivity: 0.232 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=27.050, dual_mean=27.050, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [116] R343
    Average sensitivity: 0.108 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.200, slack_max_ratio=838506.130, slack_mean_ratio=838506.130
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [117] R344
    Average sensitivity: 0.108 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.200, slack_max_ratio=838506.130, slack_mean_ratio=838506.130
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [118] R346
    Average sensitivity: 0.108 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.200, slack_max_ratio=838506.130, slack_mean_ratio=838506.130
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [119] R699
    Average sensitivity: 0.108 | Max sensitivity: 0.232 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=26.932, dual_mean=26.932, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [120] R405
    Average sensitivity: 0.107 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.280, slack_max_ratio=14000000.021, slack_mean_ratio=14000000.021
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [121] R415
    Average sensitivity: 0.106 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.280, slack_max_ratio=14000000.019, slack_mean_ratio=14000000.019
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [122] R419
    Average sensitivity: 0.105 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.042, dual_mean=0.042, binding=0.200, slack_max_ratio=4637614.044, slack_mean_ratio=4637614.044
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [123] R509
    Average sensitivity: 0.105 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.049, dual_mean=0.049, binding=0.280, slack_max_ratio=312406.310, slack_mean_ratio=312406.310
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [124] R507
    Average sensitivity: 0.104 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.045, dual_mean=0.045, binding=0.280, slack_max_ratio=770802.271, slack_mean_ratio=770802.271
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [125] R19
    Average sensitivity: 0.104 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.240, slack_max_ratio=4600000.572, slack_mean_ratio=4600000.572
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [126] R439
    Average sensitivity: 0.103 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.025, dual_mean=0.025, binding=0.160, slack_max_ratio=666666.978, slack_mean_ratio=666666.978
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [127] R57
    Average sensitivity: 0.103 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.120, slack_max_ratio=1998715.610, slack_mean_ratio=1998715.610
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [128] R301
    Average sensitivity: 0.103 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.200, slack_max_ratio=1415100.114, slack_mean_ratio=1415100.114
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [129] R697
    Average sensitivity: 0.103 | Max sensitivity: 0.232 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=25.636, dual_mean=25.636, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [130] R430
    Average sensitivity: 0.102 | Max sensitivity: 0.365 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.237, dual_mean=0.237, binding=0.280, slack_max_ratio=6054341.662, slack_mean_ratio=6054341.662
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [131] R714
    Average sensitivity: 0.101 | Max sensitivity: 0.279 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=25.313, dual_mean=25.313, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [132] R83
    Average sensitivity: 0.101 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.280, slack_max_ratio=4000000.200, slack_mean_ratio=4000000.200
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [133] R392
    Average sensitivity: 0.101 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.034, dual_mean=0.034, binding=0.280, slack_max_ratio=0.280, slack_mean_ratio=0.280
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [134] R395
    Average sensitivity: 0.101 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.030, dual_mean=0.030, binding=0.280, slack_max_ratio=14000000.000, slack_mean_ratio=14000000.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [135] R402
    Average sensitivity: 0.101 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.029, dual_mean=0.029, binding=0.280, slack_max_ratio=0.280, slack_mean_ratio=0.280
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [136] R412
    Average sensitivity: 0.101 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.024, dual_mean=0.024, binding=0.280, slack_max_ratio=0.280, slack_mean_ratio=0.280
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [137] R95
    Average sensitivity: 0.101 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.280, slack_max_ratio=7998715.450, slack_mean_ratio=7998715.450
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [138] R27
    Average sensitivity: 0.101 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.280, slack_max_ratio=4000000.200, slack_mean_ratio=4000000.200
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [139] R26
    Average sensitivity: 0.101 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.280, slack_max_ratio=10000000.080, slack_mean_ratio=10000000.080
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [140] R80
    Average sensitivity: 0.101 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.280, slack_max_ratio=4659032.956, slack_mean_ratio=4659032.956
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [141] R94
    Average sensitivity: 0.101 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.280, slack_max_ratio=6000000.160, slack_mean_ratio=6000000.160
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [142] R438
    Average sensitivity: 0.101 | Max sensitivity: 0.364 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.166, dual_mean=0.166, binding=0.240, slack_max_ratio=3000000.205, slack_mean_ratio=3000000.205
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [143] R113
    Average sensitivity: 0.100 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.028, dual_mean=0.028, binding=0.240, slack_max_ratio=4202772.481, slack_mean_ratio=4202772.481
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [144] R155
    Average sensitivity: 0.099 | Max sensitivity: 0.362 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.193, dual_mean=0.193, binding=0.240, slack_max_ratio=4185584.529, slack_mean_ratio=4185584.529
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [145] R455
    Average sensitivity: 0.098 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.240, slack_max_ratio=10000000.083, slack_mean_ratio=10000000.083
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [146] R651
    Average sensitivity: 0.098 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.240, slack_max_ratio=3854.210, slack_mean_ratio=3854.210
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [147] R65
    Average sensitivity: 0.097 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.120, slack_max_ratio=0.300, slack_mean_ratio=0.300
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [148] R441
    Average sensitivity: 0.096 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.080, slack_max_ratio=0.342, slack_mean_ratio=0.342
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [149] R43
    Average sensitivity: 0.095 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.160, slack_max_ratio=2000000.246, slack_mean_ratio=2000000.246
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

  [150] R355
    Average sensitivity: 0.095 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 2,463.24
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.120, slack_max_ratio=3850583.958, slack_mean_ratio=3850583.958
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250702', '20250730', '20250701', '20250731', '20250715']

============================================================
