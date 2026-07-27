
============================================================
Batch Attribution Analysis Report
============================================================

[Per-Period Objective Summary] (16 periods)
  20250615: objective_diff=-42,151.70, top_constraint=C4_RT_dis_ramp_up, worst_forecast=lambda_RT
  20250616: objective_diff=-44,470.90, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_RT
  20250617: objective_diff=-24,440.93, top_constraint=C5_RT_ch_ramp_up, worst_forecast=lambda_RT
  20250618: objective_diff=-38,333.18, top_constraint=C2_RT_dis_limit, worst_forecast=lambda_RT
  20250619: objective_diff=-41,335.56, top_constraint=C9_RT_POI_export, worst_forecast=lambda_RT
  20250620: objective_diff=-27,968.64, top_constraint=C2_RT_dis_limit, worst_forecast=lambda_RT
  20250621: objective_diff=-39,839.47, top_constraint=C3_RT_ch_limit, worst_forecast=lambda_RT
  20250622: objective_diff=-40,452.78, top_constraint=C2_RT_dis_limit, worst_forecast=lambda_RT
  20250623: objective_diff=-24,852.63, top_constraint=C3_RT_ch_limit, worst_forecast=lambda_RT
  20250624: objective_diff=-17,927.40, top_constraint=C4_RT_dis_ramp_up, worst_forecast=lambda_RT
  20250625: objective_diff=-817.06, top_constraint=C2_RT_dis_limit, worst_forecast=lambda_RT
  20250626: objective_diff=-20,362.54, top_constraint=C9_RT_POI_export, worst_forecast=lambda_RT
  20250627: objective_diff=-33,832.51, top_constraint=C3_RT_ch_limit, worst_forecast=lambda_RT
  20250628: objective_diff=-49,283.43, top_constraint=C8_DA_POI_export, worst_forecast=lambda_RT
  20250629: objective_diff=-34,438.93, top_constraint=C8_DA_POI_export, worst_forecast=lambda_RT
  20250630: objective_diff=-24,497.45, top_constraint=C2_RT_dis_limit, worst_forecast=lambda_RT

[Optimization Model Attribution Across Periods]

============================================================
Batch Attribution Summary
============================================================

[High-Frequency Sensitive Constraints Across Periods] (16 periods)

  C4_RT_dis_ramp_up:
    Frequency: 16/16 (100.0%)
    Average sensitivity: 0.688
    Average dual change: 36.60
    Cumulative active-set change: 90 intervals

  C3_RT_ch_limit:
    Frequency: 16/16 (100.0%)
    Average sensitivity: 0.658
    Average dual change: 22.01
    Cumulative active-set change: 204 intervals

  C4_DA_ch_limit:
    Frequency: 16/16 (100.0%)
    Average sensitivity: 0.632
    Average dual change: 21.97
    Cumulative active-set change: 90 intervals

  C5_RT_ch_ramp_up:
    Frequency: 16/16 (100.0%)
    Average sensitivity: 0.650
    Average dual change: 22.70
    Cumulative active-set change: 92 intervals

  C2_RT_dis_limit:
    Frequency: 16/16 (100.0%)
    Average sensitivity: 0.695
    Average dual change: 38.75
    Cumulative active-set change: 131 intervals

[Objective Difference Statistics]
  Mean: -31562.82
  Standard deviation: 12410.54
  Max: -817.06
  Min: -49283.43

[Batch Forecast Bias Summary]
  lambda_RT: avg_MAE=23.63, avg_RMSE=30.69, avg_MBE=-0.80, normal_ratio=0.88, heavy_tail_ratio=0.50, worst_grade=INVALID
  lambda_DA: avg_MAE=16.06, avg_RMSE=22.02, avg_MBE=+4.47, normal_ratio=0.50, heavy_tail_ratio=0.69, worst_grade=INVALID
  f_PV_DA: avg_MAE=0.02, avg_RMSE=0.04, avg_MBE=+0.02, normal_ratio=0.00, heavy_tail_ratio=1.00, worst_grade=INVALID
  f_PV_RT: avg_MAE=0.01, avg_RMSE=0.01, avg_MBE=+0.00, normal_ratio=0.00, heavy_tail_ratio=1.00, worst_grade=UNRELIABLE

[Pooled Forecast-vs-Actual Statistical Analysis Across All Periods]

[Forecast Error Statistics]
  f_PV_DA: MAE=0.02, bias=+0.02, MAPE=11.6%
  f_PV_RT: MAE=0.01, bias=+0.00, MAPE=6.5%
  lambda_DA: MAE=16.06, bias=+4.47, MAPE=33.7%
  lambda_RT: MAE=23.63, bias=-0.80, MAPE=53.5%

[Forecast-vs-Actual Bias Statistical Analysis]
  Features analyzed: 4
  Worst feature by RMSE: lambda_RT (RMSE=30.79)
  Non-normal features: ['f_PV_DA', 'f_PV_RT', 'lambda_DA', 'lambda_RT']
  Heavy-tail features: ['f_PV_DA', 'f_PV_RT', 'lambda_DA', 'lambda_RT']
  Unreliable features: ['f_PV_DA', 'lambda_DA', 'lambda_RT']
  Showing top 4 of 4 feature bias reports

  [Feature] lambda_RT
    Accuracy: MAE=23.63, RMSE=30.79, MAPE=53.54%, MBE=-0.81, R2=0.971
    Distribution: std=30.78, skew=+0.05, kurtosis=+0.66, Shapiro-Wilk检验 p=0.0060, normal=False
    Quantiles: P5=-51.33, P50=-0.90, P95=47.76, heavy_tail=True (extreme_ratio=5.34%)
    Temporal: serial_corr=False, trend=改善 (-17.43)
    Conditional: high_vol_mape=0.00%, calm_mape=53.54%, direction_acc=88.15%
    Usability: INVALID | The forecast is invalid and the arbitrage logic cannot be trusted. | Recommended action: Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.

  [Feature] lambda_DA
    Accuracy: MAE=16.06, RMSE=22.51, MAPE=33.74%, MBE=+4.47, R2=0.746
    Distribution: std=22.06, skew=+1.16, kurtosis=+2.91, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-25.04, P50=1.90, P95=42.21, heavy_tail=True (extreme_ratio=5.21%)
    Temporal: serial_corr=True, trend=改善 (-17.96)
    Conditional: high_vol_mape=0.00%, calm_mape=33.74%, direction_acc=80.21%
    Usability: INVALID | The forecast is invalid and the arbitrage logic cannot be trusted. | Recommended action: Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.

  [Feature] f_PV_DA
    Accuracy: MAE=0.02, RMSE=0.05, MAPE=18.14%, MBE=+0.02, R2=0.966
    Distribution: std=0.04, skew=+1.89, kurtosis=+4.57, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-0.01, P50=0.00, P95=0.11, heavy_tail=True (extreme_ratio=8.85%)
    Temporal: serial_corr=True, trend=退化 (+2.44)
    Conditional: high_vol_mape=0.00%, calm_mape=11.57%, direction_acc=97.40%
    Usability: UNRELIABLE | Forecast error may trigger constraints incorrectly. | Recommended action: Use conservative constraints and add a 15% safety margin.

  [Feature] f_PV_RT
    Accuracy: MAE=0.01, RMSE=0.01, MAPE=9.86%, MBE=+0.00, R2=0.998
    Distribution: std=0.01, skew=+0.29, kurtosis=+5.77, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-0.01, P50=0.00, P95=0.02, heavy_tail=True (extreme_ratio=7.94%)
    Temporal: serial_corr=False, trend=改善 (-2.81)
    Conditional: high_vol_mape=0.00%, calm_mape=6.50%, direction_acc=98.83%
    Usability: RELIABLE | Forecast accuracy satisfies the requirement for a constraint threshold baseline. | Recommended action: Can be used directly to build constraints.

[Batch Summary Rows]

  Period: 20250615
    objective_pred: 53451.5
    objective_true: 11299.8
    objective_diff: -42151.7
    objective_diff_pct: -78.86
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 7
    top_sensitive_constraint: C4_RT_dis_ramp_up
    top_sensitivity_score: 0.716
    total_binding_change: 83
    worst_forecast_variable: lambda_RT
    worst_forecast_mae: 21.91
    overall_diagnosis: Highly sensitive constraints: ['C4_RT_dis_ramp_up', 'C3_RT_ch_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (-3.27) and is the main trigger of constraint sensitivity
    top1_constraint: C4_RT_dis_ramp_up
    top1_sensitivity: 0.715548
    top1_binding_change: 11
    top1_dual_max_change: 28.887
    top2_constraint: C3_RT_ch_limit
    top2_sensitivity: 0.70906
    top2_binding_change: 19
    top2_dual_max_change: 27.2651
    top3_constraint: C4_DA_ch_limit
    top3_sensitivity: 0.697028
    top3_binding_change: 10
    top3_dual_max_change: 24.257

  Period: 20250616
    objective_pred: 57570.3
    objective_true: 13099.4
    objective_diff: -44470.9
    objective_diff_pct: -77.25
    n_high_sensitivity_constraints: 4
    n_medium_sensitivity_constraints: 6
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 0.75
    total_binding_change: 73
    worst_forecast_variable: lambda_RT
    worst_forecast_mae: 23.82
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit', 'C3_DA_dis_limit', 'C5_RT_ch_ramp_up']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+11.83) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 0.75045
    top1_binding_change: 10
    top1_dual_max_change: 37.6125
    top2_constraint: C3_DA_dis_limit
    top2_sensitivity: 0.727944
    top2_binding_change: -2
    top2_dual_max_change: 76.9859
    top3_constraint: C5_RT_ch_ramp_up
    top3_sensitivity: 0.716338
    top3_binding_change: 8
    top3_dual_max_change: 29.0846

  Period: 20250617
    objective_pred: 49160.6
    objective_true: 24719.6
    objective_diff: -24440.9
    objective_diff_pct: -49.72
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 7
    top_sensitive_constraint: C5_RT_ch_ramp_up
    top_sensitivity_score: 0.738
    total_binding_change: 75
    worst_forecast_variable: lambda_RT
    worst_forecast_mae: 22.95
    overall_diagnosis: Highly sensitive constraints: ['C5_RT_ch_ramp_up', 'C4_DA_ch_limit', 'C2_RT_dis_limit']; these constraints materially affect decisions under forecast error; lambda_RT has the largest systematic bias (-6.57) and is the main trigger of constraint sensitivity
    top1_constraint: C5_RT_ch_ramp_up
    top1_sensitivity: 0.738015
    top1_binding_change: 8
    top1_dual_max_change: 34.5037
    top2_constraint: C4_DA_ch_limit
    top2_sensitivity: 0.730122
    top2_binding_change: 9
    top2_dual_max_change: 32.5306
    top3_constraint: C2_RT_dis_limit
    top3_sensitivity: 0.705321
    top3_binding_change: -14
    top3_dual_max_change: 26.3302

  Period: 20250618
    objective_pred: 73136.7
    objective_true: 34803.5
    objective_diff: -38333.2
    objective_diff_pct: -52.41
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 9
    top_sensitive_constraint: C2_RT_dis_limit
    top_sensitivity_score: 0.787
    total_binding_change: 60
    worst_forecast_variable: lambda_RT
    worst_forecast_mae: 23.38
    overall_diagnosis: Highly sensitive constraints: ['C2_RT_dis_limit', 'C4_RT_dis_ramp_up']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+10.80) and is the main trigger of constraint sensitivity
    top1_constraint: C2_RT_dis_limit
    top1_sensitivity: 0.787046
    top1_binding_change: -11
    top1_dual_max_change: 46.7615
    top2_constraint: C4_RT_dis_ramp_up
    top2_sensitivity: 0.750317
    top2_binding_change: 5
    top2_dual_max_change: 37.5793
    top3_constraint: C4_DA_ch_limit
    top3_sensitivity: 0.692458
    top3_binding_change: 7
    top3_dual_max_change: 23.1146

  Period: 20250619
    objective_pred: 102383
    objective_true: 61047.4
    objective_diff: -41335.6
    objective_diff_pct: -40.37
    n_high_sensitivity_constraints: 4
    n_medium_sensitivity_constraints: 7
    top_sensitive_constraint: C9_RT_POI_export
    top_sensitivity_score: 0.823
    total_binding_change: 58
    worst_forecast_variable: lambda_RT
    worst_forecast_mae: 21.43
    overall_diagnosis: Highly sensitive constraints: ['C9_RT_POI_export', 'C4_RT_dis_ramp_up', 'C8_DA_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+7.98) and is the main trigger of constraint sensitivity
    top1_constraint: C9_RT_POI_export
    top1_sensitivity: 0.823305
    top1_binding_change: -5
    top1_dual_max_change: 55.8264
    top2_constraint: C4_RT_dis_ramp_up
    top2_sensitivity: 0.735693
    top2_binding_change: 6
    top2_dual_max_change: 33.9234
    top3_constraint: C8_DA_POI_export
    top3_sensitivity: 0.717393
    top3_binding_change: -1
    top3_dual_max_change: 89.3483

  Period: 20250620
    objective_pred: 83230.6
    objective_true: 55261.9
    objective_diff: -27968.6
    objective_diff_pct: -33.6
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 11
    top_sensitive_constraint: C2_RT_dis_limit
    top_sensitivity_score: 0.698
    total_binding_change: 66
    worst_forecast_variable: lambda_RT
    worst_forecast_mae: 22.17
    overall_diagnosis: lambda_DA has the largest systematic bias (+6.52) and is the main trigger of constraint sensitivity
    top1_constraint: C2_RT_dis_limit
    top1_sensitivity: 0.698157
    top1_binding_change: -11
    top1_dual_max_change: 24.5392
    top2_constraint: C4_DA_ch_limit
    top2_sensitivity: 0.669683
    top2_binding_change: 5
    top2_dual_max_change: 17.4208
    top3_constraint: C4_RT_dis_ramp_up
    top3_sensitivity: 0.667011
    top3_binding_change: 6
    top3_dual_max_change: 16.7527

  Period: 20250621
    objective_pred: 94368.1
    objective_true: 54528.6
    objective_diff: -39839.5
    objective_diff_pct: -42.22
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 9
    top_sensitive_constraint: C3_RT_ch_limit
    top_sensitivity_score: 0.71
    total_binding_change: 50
    worst_forecast_variable: lambda_RT
    worst_forecast_mae: 26.19
    overall_diagnosis: Highly sensitive constraints: ['C3_RT_ch_limit']; these constraints materially affect decisions under forecast error; lambda_RT has the largest systematic bias (-12.29) and is the main trigger of constraint sensitivity
    top1_constraint: C3_RT_ch_limit
    top1_sensitivity: 0.710392
    top1_binding_change: 15
    top1_dual_max_change: 27.5979
    top2_constraint: C4_RT_dis_ramp_up
    top2_sensitivity: 0.683448
    top2_binding_change: 5
    top2_dual_max_change: 20.8619
    top3_constraint: C5_RT_ch_ramp_down
    top3_sensitivity: 0.680851
    top3_binding_change: 6
    top3_dual_max_change: 20.2128

  Period: 20250622
    objective_pred: 91763.2
    objective_true: 51310.4
    objective_diff: -40452.8
    objective_diff_pct: -44.08
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 8
    top_sensitive_constraint: C2_RT_dis_limit
    top_sensitivity_score: 0.709
    total_binding_change: 69
    worst_forecast_variable: lambda_RT
    worst_forecast_mae: 22.49
    overall_diagnosis: Highly sensitive constraints: ['C2_RT_dis_limit', 'C4_RT_dis_ramp_up']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+6.59) and is the main trigger of constraint sensitivity
    top1_constraint: C2_RT_dis_limit
    top1_sensitivity: 0.70908
    top1_binding_change: -14
    top1_dual_max_change: 27.27
    top2_constraint: C4_RT_dis_ramp_up
    top2_sensitivity: 0.705277
    top2_binding_change: 8
    top2_dual_max_change: 26.3193
    top3_constraint: C5_RT_ch_ramp_up
    top3_sensitivity: 0.696773
    top3_binding_change: 4
    top3_dual_max_change: 39.1932

  Period: 20250623
    objective_pred: 216371
    objective_true: 191518
    objective_diff: -24852.6
    objective_diff_pct: -11.49
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 10
    top_sensitive_constraint: C3_RT_ch_limit
    top_sensitivity_score: 0.685
    total_binding_change: 27
    worst_forecast_variable: lambda_RT
    worst_forecast_mae: 23.34
    overall_diagnosis: lambda_DA has the largest systematic bias (+2.76) and is the main trigger of constraint sensitivity
    top1_constraint: C3_RT_ch_limit
    top1_sensitivity: 0.685455
    top1_binding_change: 6
    top1_dual_max_change: 21.3637
    top2_constraint: C5_RT_ch_ramp_down
    top2_sensitivity: 0.640542
    top2_binding_change: 5
    top2_dual_max_change: 10.1355
    top3_constraint: C5_RT_ch_ramp_up
    top3_sensitivity: 0.627094
    top3_binding_change: 4
    top3_dual_max_change: 21.7735

  Period: 20250624
    objective_pred: 242116
    objective_true: 224189
    objective_diff: -17927.4
    objective_diff_pct: -7.4
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 8
    top_sensitive_constraint: C4_RT_dis_ramp_up
    top_sensitivity_score: 1
    total_binding_change: 28
    worst_forecast_variable: lambda_RT
    worst_forecast_mae: 20.28
    overall_diagnosis: Highly sensitive constraints: ['C4_RT_dis_ramp_up', 'C9_RT_POI_export', 'C2_RT_dis_limit']; these constraints materially affect decisions under forecast error; lambda_RT has the largest systematic bias (+5.09) and is the main trigger of constraint sensitivity
    top1_constraint: C4_RT_dis_ramp_up
    top1_sensitivity: 1
    top1_binding_change: 5
    top1_dual_max_change: 214.533
    top2_constraint: C9_RT_POI_export
    top2_sensitivity: 0.88
    top2_binding_change: -3
    top2_dual_max_change: 199.996
    top3_constraint: C2_RT_dis_limit
    top3_sensitivity: 0.82
    top3_binding_change: -2
    top3_dual_max_change: 205.059

  Period: 20250625
    objective_pred: 162404
    objective_true: 161587
    objective_diff: -817.06
    objective_diff_pct: -0.5
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 10
    top_sensitive_constraint: C2_RT_dis_limit
    top_sensitivity_score: 0.701
    total_binding_change: 24
    worst_forecast_variable: lambda_RT
    worst_forecast_mae: 22.78
    overall_diagnosis: Highly sensitive constraints: ['C2_RT_dis_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (-2.50) and is the main trigger of constraint sensitivity
    top1_constraint: C2_RT_dis_limit
    top1_sensitivity: 0.701269
    top1_binding_change: -5
    top1_dual_max_change: 25.3172
    top2_constraint: C5_RT_ch_ramp_down
    top2_sensitivity: 0.627035
    top2_binding_change: 3
    top2_dual_max_change: 36.7586
    top3_constraint: C3_RT_ch_limit
    top3_sensitivity: 0.600983
    top3_binding_change: 3
    top3_dual_max_change: 30.2458

  Period: 20250626
    objective_pred: 73194.3
    objective_true: 52831.8
    objective_diff: -20362.5
    objective_diff_pct: -27.82
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 11
    top_sensitive_constraint: C9_RT_POI_export
    top_sensitivity_score: 0.756
    total_binding_change: 83
    worst_forecast_variable: lambda_RT
    worst_forecast_mae: 22.71
    overall_diagnosis: Highly sensitive constraints: ['C9_RT_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (-2.17) and is the main trigger of constraint sensitivity
    top1_constraint: C9_RT_POI_export
    top1_sensitivity: 0.756113
    top1_binding_change: -5
    top1_dual_max_change: 39.0284
    top2_constraint: C3_DA_dis_limit
    top2_sensitivity: 0.68124
    top2_binding_change: 3
    top2_dual_max_change: 50.31
    top3_constraint: C3_RT_ch_limit
    top3_sensitivity: 0.678752
    top3_binding_change: 23
    top3_dual_max_change: 19.688

  Period: 20250627
    objective_pred: 46522
    objective_true: 12689.5
    objective_diff: -33832.5
    objective_diff_pct: -72.72
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 6
    top_sensitive_constraint: C3_RT_ch_limit
    top_sensitivity_score: 0.776
    total_binding_change: 63
    worst_forecast_variable: lambda_RT
    worst_forecast_mae: 26.41
    overall_diagnosis: Highly sensitive constraints: ['C3_RT_ch_limit', 'C4_RT_dis_ramp_up', 'C2_RT_dis_limit']; these constraints materially affect decisions under forecast error; lambda_RT has the largest systematic bias (-5.77) and is the main trigger of constraint sensitivity
    top1_constraint: C3_RT_ch_limit
    top1_sensitivity: 0.775519
    top1_binding_change: 16
    top1_dual_max_change: 43.8797
    top2_constraint: C4_RT_dis_ramp_up
    top2_sensitivity: 0.768352
    top2_binding_change: 6
    top2_dual_max_change: 42.0881
    top3_constraint: C2_RT_dis_limit
    top3_sensitivity: 0.701575
    top3_binding_change: -8
    top3_dual_max_change: 25.3937

  Period: 20250628
    objective_pred: 99690.5
    objective_true: 50407.1
    objective_diff: -49283.4
    objective_diff_pct: -49.44
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 9
    top_sensitive_constraint: C8_DA_POI_export
    top_sensitivity_score: 0.786
    total_binding_change: 51
    worst_forecast_variable: lambda_RT
    worst_forecast_mae: 25.84
    overall_diagnosis: Highly sensitive constraints: ['C8_DA_POI_export', 'C2_RT_dis_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+10.21) and is the main trigger of constraint sensitivity
    top1_constraint: C8_DA_POI_export
    top1_sensitivity: 0.786314
    top1_binding_change: 3
    top1_dual_max_change: 76.5785
    top2_constraint: C2_RT_dis_limit
    top2_sensitivity: 0.728444
    top2_binding_change: -8
    top2_dual_max_change: 32.111
    top3_constraint: C3_RT_ch_limit
    top3_sensitivity: 0.696438
    top3_binding_change: 16
    top3_dual_max_change: 24.1095

  Period: 20250629
    objective_pred: 91400.2
    objective_true: 56961.3
    objective_diff: -34438.9
    objective_diff_pct: -37.68
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 10
    top_sensitive_constraint: C8_DA_POI_export
    top_sensitivity_score: 0.82
    total_binding_change: 26
    worst_forecast_variable: lambda_RT
    worst_forecast_mae: 26.78
    overall_diagnosis: Highly sensitive constraints: ['C8_DA_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+7.93) and is the main trigger of constraint sensitivity
    top1_constraint: C8_DA_POI_export
    top1_sensitivity: 0.82
    top1_binding_change: 2
    top1_dual_max_change: 119.372
    top2_constraint: C9_RT_POI_export
    top2_sensitivity: 0.632041
    top2_binding_change: -2
    top2_dual_max_change: 53.0102
    top3_constraint: C4_RT_dis_ramp_up
    top3_sensitivity: 0.621898
    top3_binding_change: 4
    top3_dual_max_change: 20.4744

  Period: 20250630
    objective_pred: 88227.9
    objective_true: 63730.5
    objective_diff: -24497.5
    objective_diff_pct: -27.77
    n_high_sensitivity_constraints: 4
    n_medium_sensitivity_constraints: 5
    top_sensitive_constraint: C2_RT_dis_limit
    top_sensitivity_score: 0.812
    total_binding_change: 41
    worst_forecast_variable: lambda_RT
    worst_forecast_mae: 25.61
    overall_diagnosis: Highly sensitive constraints: ['C2_RT_dis_limit', 'C4_RT_dis_ramp_up', 'C8_DA_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+5.36) and is the main trigger of constraint sensitivity
    top1_constraint: C2_RT_dis_limit
    top1_sensitivity: 0.811724
    top1_binding_change: -5
    top1_dual_max_change: 52.9311
    top2_constraint: C4_RT_dis_ramp_up
    top2_sensitivity: 0.738041
    top2_binding_change: 4
    top2_dual_max_change: 49.5103
    top3_constraint: C8_DA_POI_export
    top3_sensitivity: 0.708436
    top3_binding_change: 2
    top3_dual_max_change: 72.1091

[Detailed Attribution Reports for Top 6 Objective-Impact Periods]

------------------------------------------------------------
Detailed Attribution Report for Period 20250628 (|objective_diff|=49,283.43)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 99,690.49
  Actual scenario: 50,407.06
  Difference: -49,283.43 (-49.4%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C8_DA_POI_export
      Sensitivity score: 0.786 | Priority: HIGH
      Dual change: max=76.58, mean=11.99
      Active-set change: +3 intervals
      Additional binding intervals in predicted scenario: [12, 13, 14]
      Diagnosis: Maximum dual change is 76.6, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 3 more intervals than the actual scenario; Additional binding intervals: [12, 13, 14]

  [2] C2_RT_dis_limit
      Sensitivity score: 0.728 | Priority: HIGH
      Dual change: max=32.11, mean=3.43
      Active-set change: -8 intervals
      Additional binding intervals in predicted scenario: [37, 39, 40, 47]
      Additional binding intervals in actual scenario: [11, 12, 15, 17, 21, 23, 25, 27, 29, 30, 31, 32]
      Diagnosis: The actual scenario is binding for 8 more intervals than the forecast scenario

  [3] C3_RT_ch_limit
      Sensitivity score: 0.696 | Priority: MEDIUM
      Dual change: max=24.11, mean=2.72
      Active-set change: +16 intervals
      Additional binding intervals in predicted scenario: [2, 3, 11, 12, 13, 14, 15, 17, 19, 21, 23, 24, 25, 26, 27, 29, 30, 31, 32]
      Additional binding intervals in actual scenario: [9, 37, 40]
      Diagnosis: The forecast scenario is binding for 16 more intervals than the actual scenario; Additional binding intervals: [2, 3, 11, 12, 13, 14, 15, 17, 19, 21, 23, 24, 25, 26, 27, 29, 30, 31, 32]

  [4] C4_RT_dis_ramp_down
      Sensitivity score: 0.667 | Priority: MEDIUM
      Dual change: max=16.84, mean=0.36
      Active-set change: +5 intervals
      Additional binding intervals in predicted scenario: [15, 17, 21, 23, 25]
      Diagnosis: The forecast scenario is binding for 5 more intervals than the actual scenario; Additional binding intervals: [15, 17, 21, 23, 25]

  [5] C5_RT_ch_ramp_up
      Sensitivity score: 0.667 | Priority: MEDIUM
      Dual change: max=46.81, mean=1.48
      Active-set change: +3 intervals
      Additional binding intervals in predicted scenario: [15, 17, 23, 25]
      Additional binding intervals in actual scenario: [3]
      Diagnosis: The forecast scenario is binding for 3 more intervals than the actual scenario; Additional binding intervals: [15, 17, 23, 25]

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 15.41
    Dominant constraint: C1_RT_PV_balance (contribution 19.9%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 5.58
    Dominant constraint: C1_DA_PV_balance (contribution 44.7%)

  SOC_DA:
    Maximum change: 0.82, mean change: 0.31
    Dominant constraint: C8_DA_POI_export (contribution 32.0%)

  P_PV_DA:
    Maximum change: 24.99, mean change: 5.21
    Dominant constraint: C5_DA_SOC_dyn_23 (contribution 5.9%)

  P_PV2B_DA:
    Maximum change: 25.03, mean change: 2.10
    Dominant constraint: C8_DA_POI_export (contribution 69.8%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C8_DA_POI_export (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.46
    Dominant constraint: C8_DA_POI_export (contribution 33.3%)

  P_dis_RT:
    Maximum change: 50.00, mean change: 8.39
    Dominant constraint: C1_RT_PV_balance (contribution 30.8%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 9.54
    Dominant constraint: C5_DA_SOC_dyn_23 (contribution 7.1%)

  SOC_RT:
    Maximum change: 0.42, mean change: 0.19
    Dominant constraint: C5_DA_SOC_dyn_23 (contribution 6.9%)

  P_PV_RT:
    Maximum change: 52.81, mean change: 3.93
    Dominant constraint: C5_DA_SOC_dyn_23 (contribution 6.3%)

  P_PV2B_RT:
    Maximum change: 42.63, mean change: 2.30
    Dominant constraint: C1_RT_PV_balance (contribution 47.0%)

  P_curt_RT:
    Maximum change: 34.66, mean change: 0.80
    Dominant constraint: C1_RT_PV_balance (contribution 46.8%)

  u_RT:
    Maximum change: 1.00, mean change: 0.35
    Dominant constraint: C1_RT_PV_balance (contribution 29.1%)

[Improvement Suggestions]
  Showing top 74 of 74 suggestions

  🔴 [HIGH] C8_DA_POI_export (sensitivity=0.786)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [12, 13, 14]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 76.6, mean dual change is 12.0, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+10.21, MAE=15.40
    -> [Relax] Relax the boundary of C8_DA_POI_export moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C8_DA_POI_export in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +10.21); introduce an asymmetric margin in C8_DA_POI_export to leave more buffer for overestimation

  🔴 [HIGH] C2_RT_dis_limit (sensitivity=0.728)
    Evidence: The actual scenario is additionally binding for 8 intervals (intervals [11, 12, 15, 17, 21, 23, 25, 27, 29, 30, 31, 32]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked

  🟡 [MEDIUM] C3_RT_ch_limit (sensitivity=0.696)
    Evidence: The forecast scenario is additionally binding for 16 intervals (intervals [2, 3, 11, 12, 13, 14, 15, 17, 19, 21, 23, 24, 25, 26, 27, 29, 30, 31, 32]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.667)
    Evidence: The forecast scenario is additionally binding for 5 intervals (intervals [15, 17, 21, 23, 25]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: f_PV_DA, bias=+0.05, MAE=0.05
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error
    -> [Asymmetric constraint] f_PV_DA is systematically overestimated (bias +0.05); introduce an asymmetric margin in C4_RT_dis_ramp_down to leave more buffer for overestimation

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.667)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [15, 17, 23, 25]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: f_PV_DA, bias=+0.05, MAE=0.05
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error
    -> [Asymmetric constraint] f_PV_DA is systematically overestimated (bias +0.05); introduce an asymmetric margin in C5_RT_ch_ramp_up to leave more buffer for overestimation

  🟡 [MEDIUM] C4_RT_dis_ramp_up (sensitivity=0.628)
    Evidence: The forecast scenario is additionally binding for 6 intervals (intervals [12, 16, 20, 22, 24, 41]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_down (sensitivity=0.557)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [8, 16, 20, 24, 26]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C4_DA_ch_limit (sensitivity=0.553)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [3, 7, 10, 11, 12, 14, 23]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_DA, bias=+10.21, MAE=15.40
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +10.21); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C9_RT_POI_export (sensitivity=0.496)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [29, 30, 31, 32]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=+0.50, MAE=25.84
    -> [Relax] Relax the boundary of C9_RT_POI_export moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +0.50); introduce an asymmetric margin in C9_RT_POI_export to leave more buffer for overestimation

  🟡 [MEDIUM] C3_DA_dis_limit (sensitivity=0.447)
    Evidence: Related forecast error: f_PV_RT, bias=+0.00, MAE=0.01
    -> [Asymmetric constraint] f_PV_RT is systematically overestimated (bias +0.00); introduce an asymmetric margin in C3_DA_dis_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C10_RT_POI_import (sensitivity=0.420)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [2, 3, 19]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C10_RT_POI_import moderately to leave buffer against forecast error

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 557.5, mean dual change is 557.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 557.5, mean dual change is 557.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 2325.2, mean dual change is 2325.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 2325.2, mean dual change is 2325.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 2325.2, mean dual change is 2325.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 557.5, mean dual change is 557.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 8427.5, mean dual change is 8427.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 557.5, mean dual change is 557.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 535.4, mean dual change is 535.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 535.4, mean dual change is 535.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 535.4, mean dual change is 535.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 535.4, mean dual change is 535.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 535.4, mean dual change is 535.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 535.4, mean dual change is 535.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 118.6, mean dual change is 118.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 118.6, mean dual change is 118.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 118.6, mean dual change is 118.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 1682.0, mean dual change is 1682.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 1682.0, mean dual change is 1682.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 1682.0, mean dual change is 1682.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 1682.0, mean dual change is 1682.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 1682.0, mean dual change is 1682.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 1682.0, mean dual change is 1682.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 1682.0, mean dual change is 1682.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 1682.0, mean dual change is 1682.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 1682.0, mean dual change is 1682.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 118.6, mean dual change is 118.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 1682.0, mean dual change is 1682.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 1682.0, mean dual change is 1682.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 1682.0, mean dual change is 1682.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 1682.0, mean dual change is 1682.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 1682.0, mean dual change is 1682.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 1682.0, mean dual change is 1682.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 1682.0, mean dual change is 1682.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 1682.0, mean dual change is 1682.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 1682.0, mean dual change is 1682.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 1682.0, mean dual change is 1682.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 118.6, mean dual change is 118.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 1682.0, mean dual change is 1682.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 1682.0, mean dual change is 1682.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 1682.0, mean dual change is 1682.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 3960.0, mean dual change is 3960.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 3960.0, mean dual change is 3960.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 3960.0, mean dual change is 3960.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 3960.0, mean dual change is 3960.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 3960.0, mean dual change is 3960.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 3960.0, mean dual change is 3960.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 3960.0, mean dual change is 3960.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 118.6, mean dual change is 118.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 3960.0, mean dual change is 3960.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 3960.0, mean dual change is 3960.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 3960.0, mean dual change is 3960.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 3960.0, mean dual change is 3960.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 3960.0, mean dual change is 3960.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 3960.0, mean dual change is 3960.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 3960.0, mean dual change is 3960.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_47 (sensitivity=0.400)
    Evidence: Maximum dual change is 3960.0, mean dual change is 3960.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_47 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 118.6, mean dual change is 118.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 118.6, mean dual change is 118.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 118.6, mean dual change is 118.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 118.6, mean dual change is 118.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 118.6, mean dual change is 118.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C9_DA_POI_import (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [7]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C9_DA_POI_import moderately to leave buffer against forecast error

[Overall Diagnosis]
  Highly sensitive constraints: ['C8_DA_POI_export', 'C2_RT_dis_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+10.21) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250616 (|objective_diff|=44,470.90)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 57,570.27
  Actual scenario: 13,099.38
  Difference: -44,470.90 (-77.2%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C4_DA_ch_limit
      Sensitivity score: 0.750 | Priority: HIGH
      Dual change: max=37.61, mean=5.60
      Active-set change: +10 intervals
      Additional binding intervals in predicted scenario: [0, 1, 6, 7, 8, 9, 10, 11, 16, 17]
      Diagnosis: The forecast scenario is binding for 10 more intervals than the actual scenario; Additional binding intervals: [0, 1, 6, 7, 8, 9, 10, 11, 16, 17]

  [2] C3_DA_dis_limit
      Sensitivity score: 0.728 | Priority: HIGH
      Dual change: max=76.99, mean=11.33
      Active-set change: -2 intervals
      Additional binding intervals in predicted scenario: [21]
      Additional binding intervals in actual scenario: [1, 9, 20]
      Diagnosis: Maximum dual change is 77.0, indicating that forecast error materially changed the marginal value of this constraint; The actual scenario is binding for 2 more intervals than the forecast scenario

  [3] C5_RT_ch_ramp_up
      Sensitivity score: 0.716 | Priority: HIGH
      Dual change: max=29.08, mean=1.17
      Active-set change: +8 intervals
      Additional binding intervals in predicted scenario: [5, 10, 15, 18, 20, 24, 33, 40, 44]
      Additional binding intervals in actual scenario: [3]
      Diagnosis: The forecast scenario is binding for 8 more intervals than the actual scenario; Additional binding intervals: [5, 10, 15, 18, 20, 24, 33, 40, 44]

  [4] C3_RT_ch_limit
      Sensitivity score: 0.701 | Priority: HIGH
      Dual change: max=25.15, mean=2.99
      Active-set change: +13 intervals
      Additional binding intervals in predicted scenario: [1, 2, 14, 17, 20, 22, 23, 24, 27, 28, 29, 30, 31, 32, 33, 34, 46, 47]
      Additional binding intervals in actual scenario: [5, 8, 9, 10, 16]
      Diagnosis: The forecast scenario is binding for 13 more intervals than the actual scenario; Additional binding intervals: [1, 2, 14, 17, 20, 22, 23, 24, 27, 28, 29, 30, 31, 32, 33, 34, 46, 47]

  [5] C2_RT_dis_limit
      Sensitivity score: 0.692 | Priority: MEDIUM
      Dual change: max=22.97, mean=3.67
      Active-set change: -13 intervals
      Additional binding intervals in predicted scenario: [16, 41]
      Additional binding intervals in actual scenario: [14, 17, 20, 22, 24, 27, 29, 32, 33, 37, 38, 40, 42, 46, 47]
      Diagnosis: The actual scenario is binding for 13 more intervals than the forecast scenario

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 10.18
    Dominant constraint: C1_DA_PV_balance (contribution 45.1%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 15.29
    Dominant constraint: C6_RT_SOC_dyn_44 (contribution 4.7%)

  SOC_DA:
    Maximum change: 0.58, mean change: 0.15
    Dominant constraint: C6_RT_SOC_dyn_44 (contribution 4.6%)

  P_PV_DA:
    Maximum change: 6.18, mean change: 1.62
    Dominant constraint: C6_RT_SOC_dyn_44 (contribution 4.4%)

  P_PV2B_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.21
    Dominant constraint: C1_DA_PV_balance (contribution 49.6%)

  P_dis_RT:
    Maximum change: 50.00, mean change: 15.25
    Dominant constraint: C1_RT_PV_balance (contribution 37.8%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 13.77
    Dominant constraint: C6_RT_SOC_dyn_44 (contribution 4.6%)

  SOC_RT:
    Maximum change: 0.80, mean change: 0.22
    Dominant constraint: C6_RT_SOC_dyn_44 (contribution 4.5%)

  P_PV_RT:
    Maximum change: 32.83, mean change: 2.95
    Dominant constraint: C6_RT_SOC_dyn_44 (contribution 4.1%)

  P_PV2B_RT:
    Maximum change: 20.00, mean change: 2.50
    Dominant constraint: C1_RT_PV_balance (contribution 30.8%)

  P_curt_RT:
    Maximum change: 14.75, mean change: 0.33
    Dominant constraint: C1_RT_PV_balance (contribution 39.6%)

  u_RT:
    Maximum change: 1.00, mean change: 0.38
    Dominant constraint: C1_RT_PV_balance (contribution 32.0%)

[Improvement Suggestions]
  Showing top 83 of 83 suggestions

  🔴 [HIGH] C4_DA_ch_limit (sensitivity=0.750)
    Evidence: The forecast scenario is additionally binding for 10 intervals (intervals [0, 1, 6, 7, 8, 9, 10, 11, 16, 17]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_DA, bias=+11.83, MAE=21.77
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +11.83); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for overestimation

  🔴 [HIGH] C3_DA_dis_limit (sensitivity=0.728)
    Evidence: The actual scenario is additionally binding for 2 intervals (intervals [1, 9, 20]), indicating that forecast error hid the need for this constraint
    Evidence: Maximum dual change is 77.0, mean dual change is 11.3, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+11.83, MAE=21.77
    -> [Tighten] Add a safety margin to C3_DA_dis_limit to prevent forecast error from causing the constraint to be overlooked
    -> [Objective improvement] Introduce a robustness penalty related to C3_DA_dis_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +11.83); introduce an asymmetric margin in C3_DA_dis_limit to leave more buffer for overestimation

  🔴 [HIGH] C5_RT_ch_ramp_up (sensitivity=0.716)
    Evidence: The forecast scenario is additionally binding for 8 intervals (intervals [5, 10, 15, 18, 20, 24, 33, 40, 44]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error

  🔴 [HIGH] C3_RT_ch_limit (sensitivity=0.701)
    Evidence: The forecast scenario is additionally binding for 13 intervals (intervals [1, 2, 14, 17, 20, 22, 23, 24, 27, 28, 29, 30, 31, 32, 33, 34, 46, 47]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error

  🟡 [MEDIUM] C2_RT_dis_limit (sensitivity=0.692)
    Evidence: The actual scenario is additionally binding for 13 intervals (intervals [14, 17, 20, 22, 24, 27, 29, 32, 33, 37, 38, 40, 42, 46, 47]), indicating that forecast error hid the need for this constraint
    Evidence: Related forecast error: lambda_RT, bias=-0.81, MAE=23.82
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked
    -> [Asymmetric constraint] lambda_RT is systematically underestimated (bias -0.81); introduce an asymmetric margin in C2_RT_dis_limit to leave more buffer for underestimation

  🟡 [MEDIUM] C5_RT_ch_ramp_down (sensitivity=0.672)
    Evidence: The forecast scenario is additionally binding for 10 intervals (intervals [3, 8, 11, 13, 16, 19, 21, 26, 34, 41, 45]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_DA, bias=+11.83, MAE=21.77
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +11.83); introduce an asymmetric margin in C5_RT_ch_ramp_down to leave more buffer for overestimation

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.663)
    Evidence: The forecast scenario is additionally binding for 6 intervals (intervals [17, 20, 24, 31, 33, 35, 40]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: f_PV_RT, bias=+0.00, MAE=0.00
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error
    -> [Asymmetric constraint] f_PV_RT is systematically overestimated (bias +0.00); introduce an asymmetric margin in C4_RT_dis_ramp_down to leave more buffer for overestimation

  🟡 [MEDIUM] C4_RT_dis_ramp_up (sensitivity=0.658)
    Evidence: The forecast scenario is additionally binding for 7 intervals (intervals [16, 19, 21, 27, 34, 36, 38, 41, 46]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_DA, bias=+11.83, MAE=21.77
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +11.83); introduce an asymmetric margin in C4_RT_dis_ramp_up to leave more buffer for overestimation

  🟡 [MEDIUM] C10_RT_POI_import (sensitivity=0.420)
    Evidence: The actual scenario is additionally binding for 2 intervals (intervals [5, 8, 9, 10]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C10_RT_POI_import to prevent forecast error from causing the constraint to be overlooked

  🟡 [MEDIUM] C9_DA_POI_import (sensitivity=0.420)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [0, 6, 7]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C9_DA_POI_import moderately to leave buffer against forecast error

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 953.2, mean dual change is 953.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 953.2, mean dual change is 953.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 539.1, mean dual change is 539.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 539.1, mean dual change is 539.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 539.1, mean dual change is 539.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 539.1, mean dual change is 539.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 539.1, mean dual change is 539.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 539.1, mean dual change is 539.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 5579.6, mean dual change is 5579.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 5579.6, mean dual change is 5579.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 3694.2, mean dual change is 3694.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 3694.2, mean dual change is 3694.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 539.1, mean dual change is 539.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 3694.2, mean dual change is 3694.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 3694.2, mean dual change is 3694.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 539.1, mean dual change is 539.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 539.1, mean dual change is 539.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 539.1, mean dual change is 539.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 539.1, mean dual change is 539.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 539.1, mean dual change is 539.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 539.1, mean dual change is 539.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 539.1, mean dual change is 539.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 788.8, mean dual change is 788.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 788.8, mean dual change is 788.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 788.8, mean dual change is 788.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 788.8, mean dual change is 788.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 788.8, mean dual change is 788.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 788.8, mean dual change is 788.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 1063.7, mean dual change is 1063.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 1063.7, mean dual change is 1063.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 735.0, mean dual change is 735.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 2762.3, mean dual change is 2762.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 2762.3, mean dual change is 2762.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 2762.3, mean dual change is 2762.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 788.8, mean dual change is 788.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 2762.3, mean dual change is 2762.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 2762.3, mean dual change is 2762.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 2762.3, mean dual change is 2762.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 2762.3, mean dual change is 2762.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 2762.3, mean dual change is 2762.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 2762.3, mean dual change is 2762.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 2762.3, mean dual change is 2762.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 2762.3, mean dual change is 2762.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 2762.3, mean dual change is 2762.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 2762.3, mean dual change is 2762.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 788.8, mean dual change is 788.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 2762.3, mean dual change is 2762.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 2762.3, mean dual change is 2762.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 2762.3, mean dual change is 2762.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 2762.3, mean dual change is 2762.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 2762.3, mean dual change is 2762.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 382.6, mean dual change is 382.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 382.6, mean dual change is 382.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 382.6, mean dual change is 382.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 382.6, mean dual change is 382.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 382.6, mean dual change is 382.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 788.8, mean dual change is 788.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 382.6, mean dual change is 382.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 2349.3, mean dual change is 2349.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 2349.3, mean dual change is 2349.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 2349.3, mean dual change is 2349.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 6206.4, mean dual change is 6206.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 6206.4, mean dual change is 6206.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 6206.4, mean dual change is 6206.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_47 (sensitivity=0.400)
    Evidence: Maximum dual change is 6206.4, mean dual change is 6206.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_47 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 788.8, mean dual change is 788.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 788.8, mean dual change is 788.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 788.8, mean dual change is 788.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 788.8, mean dual change is 788.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 788.8, mean dual change is 788.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C1_DA_PV_balance (sensitivity=0.388)
    Evidence: Maximum dual change is 97.0, mean dual change is 21.3, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+11.83, MAE=21.77
    -> [Objective improvement] Introduce a robustness penalty related to C1_DA_PV_balance in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +11.83); introduce an asymmetric margin in C1_DA_PV_balance to leave more buffer for overestimation

  🟢 [LOW] C8_DA_POI_export (sensitivity=0.300)

  🟢 [LOW] C9_RT_POI_export (sensitivity=0.300)

[Overall Diagnosis]
  Highly sensitive constraints: ['C4_DA_ch_limit', 'C3_DA_dis_limit', 'C5_RT_ch_ramp_up']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+11.83) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250615 (|objective_diff|=42,151.70)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 53,451.47
  Actual scenario: 11,299.78
  Difference: -42,151.70 (-78.9%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C4_RT_dis_ramp_up
      Sensitivity score: 0.716 | Priority: HIGH
      Dual change: max=28.89, mean=3.00
      Active-set change: +11 intervals
      Additional binding intervals in predicted scenario: [6, 9, 11, 13, 16, 18, 22, 24, 32, 36, 38, 40]
      Additional binding intervals in actual scenario: [37]
      Diagnosis: The forecast scenario is binding for 11 more intervals than the actual scenario; Additional binding intervals: [6, 9, 11, 13, 16, 18, 22, 24, 32, 36, 38, 40]

  [2] C3_RT_ch_limit
      Sensitivity score: 0.709 | Priority: HIGH
      Dual change: max=27.27, mean=2.31
      Active-set change: +19 intervals
      Additional binding intervals in predicted scenario: [4, 5, 10, 15, 17, 19, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 33, 34, 35, 36, 46, 47]
      Additional binding intervals in actual scenario: [8, 9, 11, 13]
      Diagnosis: The forecast scenario is binding for 19 more intervals than the actual scenario; Additional binding intervals: [4, 5, 10, 15, 17, 19, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 33, 34, 35, 36, 46, 47]

  [3] C4_DA_ch_limit
      Sensitivity score: 0.697 | Priority: MEDIUM
      Dual change: max=24.26, mean=4.53
      Active-set change: +10 intervals
      Additional binding intervals in predicted scenario: [7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 23]
      Additional binding intervals in actual scenario: [5, 19]
      Diagnosis: The forecast scenario is binding for 10 more intervals than the actual scenario; Additional binding intervals: [7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 23]

  [4] C5_RT_ch_ramp_up
      Sensitivity score: 0.688 | Priority: MEDIUM
      Dual change: max=21.88, mean=2.05
      Active-set change: +9 intervals
      Additional binding intervals in predicted scenario: [2, 7, 12, 15, 17, 19, 27, 33, 37, 39]
      Additional binding intervals in actual scenario: [5]
      Diagnosis: The forecast scenario is binding for 9 more intervals than the actual scenario; Additional binding intervals: [2, 7, 12, 15, 17, 19, 27, 33, 37, 39]

  [5] C2_RT_dis_limit
      Sensitivity score: 0.685 | Priority: MEDIUM
      Dual change: max=21.23, mean=2.76
      Active-set change: -12 intervals
      Additional binding intervals in predicted scenario: [38, 45]
      Additional binding intervals in actual scenario: [7, 10, 12, 14, 15, 17, 19, 23, 24, 25, 27, 33, 39, 41]
      Diagnosis: The actual scenario is binding for 12 more intervals than the forecast scenario

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 20.68
    Dominant constraint: C1_DA_PV_balance (contribution 35.0%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 13.91
    Dominant constraint: C1_DA_PV_balance (contribution 34.5%)

  SOC_DA:
    Maximum change: 1.00, mean change: 0.29
    Dominant constraint: C1_DA_PV_balance (contribution 34.8%)

  P_PV_DA:
    Maximum change: 7.85, mean change: 1.27
    Dominant constraint: C5_DA_SOC_dyn_21 (contribution 9.6%)

  P_PV2B_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_RT_dis_ramp_up (contribution 0.0%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_RT_dis_ramp_up (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.46
    Dominant constraint: C1_DA_PV_balance (contribution 34.0%)

  P_dis_RT:
    Maximum change: 50.00, mean change: 14.31
    Dominant constraint: C1_RT_PV_balance (contribution 35.5%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 17.89
    Dominant constraint: C1_DA_PV_balance (contribution 26.4%)

  SOC_RT:
    Maximum change: 0.94, mean change: 0.39
    Dominant constraint: C1_DA_PV_balance (contribution 27.3%)

  P_PV_RT:
    Maximum change: 41.94, mean change: 6.37
    Dominant constraint: C1_RT_PV_balance (contribution 13.3%)

  P_PV2B_RT:
    Maximum change: 39.71, mean change: 4.69
    Dominant constraint: C1_RT_PV_balance (contribution 35.9%)

  P_curt_RT:
    Maximum change: 40.43, mean change: 1.40
    Dominant constraint: C3_RT_ch_limit (contribution 47.8%)

  u_RT:
    Maximum change: 1.00, mean change: 0.35
    Dominant constraint: C1_RT_PV_balance (contribution 32.6%)

[Improvement Suggestions]
  Showing top 84 of 84 suggestions

  🔴 [HIGH] C4_RT_dis_ramp_up (sensitivity=0.716)
    Evidence: The forecast scenario is additionally binding for 11 intervals (intervals [6, 9, 11, 13, 16, 18, 22, 24, 32, 36, 38, 40]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error

  🔴 [HIGH] C3_RT_ch_limit (sensitivity=0.709)
    Evidence: The forecast scenario is additionally binding for 19 intervals (intervals [4, 5, 10, 15, 17, 19, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 33, 34, 35, 36, 46, 47]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=-0.69, MAE=21.91
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically underestimated (bias -0.69); introduce an asymmetric margin in C3_RT_ch_limit to leave more buffer for underestimation

  🟡 [MEDIUM] C4_DA_ch_limit (sensitivity=0.697)
    Evidence: The forecast scenario is additionally binding for 10 intervals (intervals [7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 23]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_DA, bias=-3.27, MAE=17.36
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_DA is systematically underestimated (bias -3.27); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for underestimation

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.688)
    Evidence: The forecast scenario is additionally binding for 9 intervals (intervals [2, 7, 12, 15, 17, 19, 27, 33, 37, 39]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=-0.69, MAE=21.91
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically underestimated (bias -0.69); introduce an asymmetric margin in C5_RT_ch_ramp_up to leave more buffer for underestimation

  🟡 [MEDIUM] C2_RT_dis_limit (sensitivity=0.685)
    Evidence: The actual scenario is additionally binding for 12 intervals (intervals [7, 10, 12, 14, 15, 17, 19, 23, 24, 25, 27, 33, 39, 41]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.662)
    Evidence: The forecast scenario is additionally binding for 9 intervals (intervals [7, 10, 12, 15, 17, 19, 27, 33, 37, 39]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: f_PV_DA, bias=+0.01, MAE=0.01
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error
    -> [Asymmetric constraint] f_PV_DA is systematically overestimated (bias +0.01); introduce an asymmetric margin in C4_RT_dis_ramp_down to leave more buffer for overestimation

  🟡 [MEDIUM] C5_RT_ch_ramp_down (sensitivity=0.642)
    Evidence: The forecast scenario is additionally binding for 8 intervals (intervals [5, 11, 13, 16, 18, 31, 36, 38, 40]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=-0.69, MAE=21.91
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically underestimated (bias -0.69); introduce an asymmetric margin in C5_RT_ch_ramp_down to leave more buffer for underestimation

  🟡 [MEDIUM] C10_RT_POI_import (sensitivity=0.540)
    Evidence: The actual scenario is additionally binding for 4 intervals (intervals [7, 8, 9, 11, 12, 13, 14]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C10_RT_POI_import to prevent forecast error from causing the constraint to be overlooked

  🟡 [MEDIUM] C3_DA_dis_limit (sensitivity=0.513)
    Evidence: Maximum dual change is 53.3, mean dual change is 7.8, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=-3.27, MAE=17.36
    -> [Objective improvement] Introduce a robustness penalty related to C3_DA_dis_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically underestimated (bias -3.27); introduce an asymmetric margin in C3_DA_dis_limit to leave more buffer for underestimation

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 1005.3, mean dual change is 1005.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 1005.3, mean dual change is 1005.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 307.0, mean dual change is 307.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 307.0, mean dual change is 307.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 307.0, mean dual change is 307.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 307.0, mean dual change is 307.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 307.0, mean dual change is 307.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 307.0, mean dual change is 307.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 307.0, mean dual change is 307.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 307.0, mean dual change is 307.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 2454.2, mean dual change is 2454.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 2454.2, mean dual change is 2454.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 1005.3, mean dual change is 1005.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 2454.2, mean dual change is 2454.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 5466.4, mean dual change is 5466.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 668.3, mean dual change is 668.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 668.3, mean dual change is 668.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 1005.3, mean dual change is 1005.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 1005.3, mean dual change is 1005.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 1005.3, mean dual change is 1005.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 1005.3, mean dual change is 1005.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 1005.3, mean dual change is 1005.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 307.0, mean dual change is 307.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 307.0, mean dual change is 307.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 1329.8, mean dual change is 1329.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 1329.8, mean dual change is 1329.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 1329.8, mean dual change is 1329.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 1329.8, mean dual change is 1329.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 1329.8, mean dual change is 1329.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 1329.8, mean dual change is 1329.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 1329.8, mean dual change is 1329.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 1329.8, mean dual change is 1329.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 1329.8, mean dual change is 1329.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 5170.9, mean dual change is 5170.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_47 (sensitivity=0.400)
    Evidence: Maximum dual change is 5170.9, mean dual change is 5170.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_47 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C9_DA_POI_import (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [7, 9]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C9_DA_POI_import moderately to leave buffer against forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.324)
    Evidence: Maximum dual change is 81.0, mean dual change is 81.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C8_DA_POI_export (sensitivity=0.300)

  🟢 [LOW] C9_RT_POI_export (sensitivity=0.300)

[Overall Diagnosis]
  Highly sensitive constraints: ['C4_RT_dis_ramp_up', 'C3_RT_ch_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (-3.27) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250619 (|objective_diff|=41,335.56)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 102,382.96
  Actual scenario: 61,047.40
  Difference: -41,335.56 (-40.4%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C9_RT_POI_export
      Sensitivity score: 0.823 | Priority: HIGH
      Dual change: max=55.83, mean=2.83
      Active-set change: -5 intervals
      Additional binding intervals in predicted scenario: [39]
      Additional binding intervals in actual scenario: [24, 25, 30, 31, 33, 41]
      Diagnosis: Maximum dual change is 55.8, indicating that forecast error materially changed the marginal value of this constraint; The actual scenario is binding for 5 more intervals than the forecast scenario

  [2] C4_RT_dis_ramp_up
      Sensitivity score: 0.736 | Priority: HIGH
      Dual change: max=33.92, mean=1.47
      Active-set change: +6 intervals
      Additional binding intervals in predicted scenario: [1, 3, 11, 14, 17, 21, 41, 43]
      Additional binding intervals in actual scenario: [23, 46]
      Diagnosis: The forecast scenario is binding for 6 more intervals than the actual scenario; Additional binding intervals: [1, 3, 11, 14, 17, 21, 41, 43]

  [3] C8_DA_POI_export
      Sensitivity score: 0.717 | Priority: HIGH
      Dual change: max=89.35, mean=13.77
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [12]
      Diagnosis: Maximum dual change is 89.3, indicating that forecast error materially changed the marginal value of this constraint; The actual scenario is binding for 1 more intervals than the forecast scenario

  [4] C4_DA_ch_limit
      Sensitivity score: 0.712 | Priority: HIGH
      Dual change: max=27.97, mean=3.68
      Active-set change: +6 intervals
      Additional binding intervals in predicted scenario: [1, 7, 8, 9, 10, 23]
      Diagnosis: The forecast scenario is binding for 6 more intervals than the actual scenario; Additional binding intervals: [1, 7, 8, 9, 10, 23]

  [5] C2_RT_dis_limit
      Sensitivity score: 0.685 | Priority: MEDIUM
      Dual change: max=21.24, mean=2.15
      Active-set change: -5 intervals
      Additional binding intervals in predicted scenario: [23, 25, 38, 41, 46]
      Additional binding intervals in actual scenario: [2, 4, 12, 14, 16, 18, 22, 28, 39, 47]
      Diagnosis: The actual scenario is binding for 5 more intervals than the forecast scenario

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 10.64
    Dominant constraint: C3_DA_dis_limit (contribution 27.3%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 10.90
    Dominant constraint: C1_DA_PV_balance (contribution 33.2%)

  SOC_DA:
    Maximum change: 0.57, mean change: 0.23
    Dominant constraint: C8_DA_POI_export (contribution 25.5%)

  P_PV_DA:
    Maximum change: 13.55, mean change: 1.78
    Dominant constraint: C5_DA_SOC_dyn_23 (contribution 5.5%)

  P_PV2B_DA:
    Maximum change: 13.57, mean change: 1.13
    Dominant constraint: C8_DA_POI_export (contribution 62.0%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C9_RT_POI_export (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.21
    Dominant constraint: C1_RT_PV_balance (contribution 28.6%)

  P_dis_RT:
    Maximum change: 50.00, mean change: 11.54
    Dominant constraint: C1_RT_PV_balance (contribution 27.9%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 11.80
    Dominant constraint: C5_DA_SOC_dyn_23 (contribution 5.6%)

  SOC_RT:
    Maximum change: 0.45, mean change: 0.15
    Dominant constraint: C5_DA_SOC_dyn_23 (contribution 5.5%)

  P_PV_RT:
    Maximum change: 52.69, mean change: 6.51
    Dominant constraint: C5_DA_SOC_dyn_23 (contribution 5.2%)

  P_PV2B_RT:
    Maximum change: 50.00, mean change: 5.80
    Dominant constraint: C1_RT_PV_balance (contribution 43.2%)

  P_curt_RT:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C9_RT_POI_export (contribution 0.0%)

  u_RT:
    Maximum change: 1.00, mean change: 0.31
    Dominant constraint: C8_DA_POI_export (contribution 24.6%)

[Improvement Suggestions]
  Showing top 84 of 84 suggestions

  🔴 [HIGH] C9_RT_POI_export (sensitivity=0.823)
    Evidence: The actual scenario is additionally binding for 5 intervals (intervals [24, 25, 30, 31, 33, 41]), indicating that forecast error hid the need for this constraint
    Evidence: Maximum dual change is 55.8, mean dual change is 2.8, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_RT, bias=-1.51, MAE=21.43
    -> [Tighten] Add a safety margin to C9_RT_POI_export to prevent forecast error from causing the constraint to be overlooked
    -> [Objective improvement] Introduce a robustness penalty related to C9_RT_POI_export in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_RT is systematically underestimated (bias -1.51); introduce an asymmetric margin in C9_RT_POI_export to leave more buffer for underestimation

  🔴 [HIGH] C4_RT_dis_ramp_up (sensitivity=0.736)
    Evidence: The forecast scenario is additionally binding for 6 intervals (intervals [1, 3, 11, 14, 17, 21, 41, 43]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error

  🔴 [HIGH] C8_DA_POI_export (sensitivity=0.717)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [12]), indicating that forecast error hid the need for this constraint
    Evidence: Maximum dual change is 89.3, mean dual change is 13.8, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+7.98, MAE=21.19
    -> [Tighten] Add a safety margin to C8_DA_POI_export to prevent forecast error from causing the constraint to be overlooked
    -> [Objective improvement] Introduce a robustness penalty related to C8_DA_POI_export in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +7.98); introduce an asymmetric margin in C8_DA_POI_export to leave more buffer for overestimation

  🔴 [HIGH] C4_DA_ch_limit (sensitivity=0.712)
    Evidence: The forecast scenario is additionally binding for 6 intervals (intervals [1, 7, 8, 9, 10, 23]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_DA, bias=+7.98, MAE=21.19
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +7.98); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C2_RT_dis_limit (sensitivity=0.685)
    Evidence: The actual scenario is additionally binding for 5 intervals (intervals [2, 4, 12, 14, 16, 18, 22, 28, 39, 47]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.678)
    Evidence: The forecast scenario is additionally binding for 7 intervals (intervals [2, 5, 7, 9, 12, 16, 20, 34]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: f_PV_DA, bias=+0.02, MAE=0.02
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error
    -> [Asymmetric constraint] f_PV_DA is systematically overestimated (bias +0.02); introduce an asymmetric margin in C5_RT_ch_ramp_up to leave more buffer for overestimation

  🟡 [MEDIUM] C3_RT_ch_limit (sensitivity=0.652)
    Evidence: The forecast scenario is additionally binding for 14 intervals (intervals [2, 4, 8, 10, 12, 16, 18, 21, 22, 28, 30, 31, 33, 39, 44, 45]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_down (sensitivity=0.629)
    Evidence: The forecast scenario is additionally binding for 7 intervals (intervals [0, 3, 8, 11, 13, 17, 21, 30]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C3_DA_dis_limit (sensitivity=0.575)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [11, 12]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: f_PV_RT, bias=+0.00, MAE=0.01
    -> [Relax] Relax the boundary of C3_DA_dis_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] f_PV_RT is systematically overestimated (bias +0.00); introduce an asymmetric margin in C3_DA_dis_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.507)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [2, 4, 12, 18, 24]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C9_DA_POI_import (sensitivity=0.420)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [1, 8, 9]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C9_DA_POI_import moderately to leave buffer against forecast error

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 878.7, mean dual change is 878.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 878.7, mean dual change is 878.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 878.7, mean dual change is 878.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 1589.4, mean dual change is 1589.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 1589.4, mean dual change is 1589.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 1589.4, mean dual change is 1589.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 1589.4, mean dual change is 1589.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 1589.4, mean dual change is 1589.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 1589.4, mean dual change is 1589.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 1589.4, mean dual change is 1589.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 1589.4, mean dual change is 1589.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 1589.4, mean dual change is 1589.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 878.7, mean dual change is 878.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 1589.4, mean dual change is 1589.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 1589.4, mean dual change is 1589.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 1589.4, mean dual change is 1589.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 6848.3, mean dual change is 6848.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 878.7, mean dual change is 878.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 878.7, mean dual change is 878.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 878.7, mean dual change is 878.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 878.7, mean dual change is 878.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 878.7, mean dual change is 878.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 878.7, mean dual change is 878.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 878.7, mean dual change is 878.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 2758.7, mean dual change is 2758.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 2758.7, mean dual change is 2758.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 1425.7, mean dual change is 1425.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 1425.7, mean dual change is 1425.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 1425.7, mean dual change is 1425.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 1425.7, mean dual change is 1425.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 1425.7, mean dual change is 1425.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 1425.7, mean dual change is 1425.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 1425.7, mean dual change is 1425.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 1425.7, mean dual change is 1425.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 1425.7, mean dual change is 1425.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 1425.7, mean dual change is 1425.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 2758.7, mean dual change is 2758.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 1425.7, mean dual change is 1425.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 1425.7, mean dual change is 1425.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 1425.7, mean dual change is 1425.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 1425.7, mean dual change is 1425.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 1425.7, mean dual change is 1425.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 1566.4, mean dual change is 1566.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 1566.4, mean dual change is 1566.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 1566.4, mean dual change is 1566.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 1566.4, mean dual change is 1566.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 1966.3, mean dual change is 1966.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 2758.7, mean dual change is 2758.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 1966.3, mean dual change is 1966.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 1966.3, mean dual change is 1966.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 1966.3, mean dual change is 1966.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 1966.3, mean dual change is 1966.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 1966.3, mean dual change is 1966.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 1966.3, mean dual change is 1966.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 1966.3, mean dual change is 1966.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 1966.3, mean dual change is 1966.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 1966.3, mean dual change is 1966.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 1966.3, mean dual change is 1966.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 2758.7, mean dual change is 2758.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 1966.3, mean dual change is 1966.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 1966.3, mean dual change is 1966.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 1966.3, mean dual change is 1966.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 1966.3, mean dual change is 1966.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 1966.3, mean dual change is 1966.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 1966.3, mean dual change is 1966.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 1966.3, mean dual change is 1966.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_47 (sensitivity=0.400)
    Evidence: Maximum dual change is 1966.3, mean dual change is 1966.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_47 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 1425.7, mean dual change is 1425.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 1425.7, mean dual change is 1425.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 1425.7, mean dual change is 1425.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 1425.7, mean dual change is 1425.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 1425.7, mean dual change is 1425.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C10_RT_POI_import (sensitivity=0.300)

[Overall Diagnosis]
  Highly sensitive constraints: ['C9_RT_POI_export', 'C4_RT_dis_ramp_up', 'C8_DA_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+7.98) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250622 (|objective_diff|=40,452.78)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 91,763.16
  Actual scenario: 51,310.38
  Difference: -40,452.78 (-44.1%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C2_RT_dis_limit
      Sensitivity score: 0.709 | Priority: HIGH
      Dual change: max=27.27, mean=6.12
      Active-set change: -14 intervals
      Additional binding intervals in predicted scenario: [37, 41, 45]
      Additional binding intervals in actual scenario: [4, 5, 6, 10, 13, 15, 17, 18, 28, 29, 30, 31, 32, 35, 38, 44, 46]
      Diagnosis: The actual scenario is binding for 14 more intervals than the forecast scenario

  [2] C4_RT_dis_ramp_up
      Sensitivity score: 0.705 | Priority: HIGH
      Dual change: max=26.32, mean=2.03
      Active-set change: +8 intervals
      Additional binding intervals in predicted scenario: [3, 5, 9, 12, 14, 16, 34, 37, 45]
      Additional binding intervals in actual scenario: [41]
      Diagnosis: The forecast scenario is binding for 8 more intervals than the actual scenario; Additional binding intervals: [3, 5, 9, 12, 14, 16, 34, 37, 45]

  [3] C5_RT_ch_ramp_up
      Sensitivity score: 0.697 | Priority: MEDIUM
      Dual change: max=39.19, mean=1.01
      Active-set change: +4 intervals
      Additional binding intervals in predicted scenario: [0, 7, 15, 26, 35]
      Additional binding intervals in actual scenario: [11]
      Diagnosis: The forecast scenario is binding for 4 more intervals than the actual scenario; Additional binding intervals: [0, 7, 15, 26, 35]

  [4] C3_RT_ch_limit
      Sensitivity score: 0.682 | Priority: MEDIUM
      Dual change: max=20.60, mean=2.39
      Active-set change: +20 intervals
      Additional binding intervals in predicted scenario: [1, 2, 4, 5, 6, 8, 10, 18, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 34, 35, 36, 46]
      Additional binding intervals in actual scenario: [14, 16, 45]
      Diagnosis: The forecast scenario is binding for 20 more intervals than the actual scenario; Additional binding intervals: [1, 2, 4, 5, 6, 8, 10, 18, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 34, 35, 36, 46]

  [5] C4_DA_ch_limit
      Sensitivity score: 0.676 | Priority: MEDIUM
      Dual change: max=19.01, mean=2.78
      Active-set change: +6 intervals
      Additional binding intervals in predicted scenario: [0, 1, 2, 3, 11, 12, 13, 14, 21]
      Additional binding intervals in actual scenario: [5, 7, 19]
      Diagnosis: The forecast scenario is binding for 6 more intervals than the actual scenario; Additional binding intervals: [0, 1, 2, 3, 11, 12, 13, 14, 21]

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 10.44
    Dominant constraint: C3_DA_dis_limit (contribution 43.6%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 11.49
    Dominant constraint: C5_DA_SOC_dyn_21 (contribution 9.4%)

  SOC_DA:
    Maximum change: 0.46, mean change: 0.15
    Dominant constraint: C5_DA_SOC_dyn_21 (contribution 9.4%)

  P_PV_DA:
    Maximum change: 37.98, mean change: 3.46
    Dominant constraint: C3_DA_dis_limit (contribution 7.5%)

  P_PV2B_DA:
    Maximum change: 50.00, mean change: 2.08
    Dominant constraint: C1_RT_PV_balance (contribution 32.4%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C2_RT_dis_limit (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.21
    Dominant constraint: C3_DA_dis_limit (contribution 43.0%)

  P_dis_RT:
    Maximum change: 44.28, mean change: 10.73
    Dominant constraint: C1_RT_PV_balance (contribution 30.8%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 15.29
    Dominant constraint: C5_DA_SOC_dyn_21 (contribution 9.3%)

  SOC_RT:
    Maximum change: 0.69, mean change: 0.24
    Dominant constraint: C5_DA_SOC_dyn_21 (contribution 8.8%)

  P_PV_RT:
    Maximum change: 51.44, mean change: 6.92
    Dominant constraint: C1_RT_PV_balance (contribution 28.8%)

  P_PV2B_RT:
    Maximum change: 50.00, mean change: 4.79
    Dominant constraint: C1_RT_PV_balance (contribution 37.4%)

  P_curt_RT:
    Maximum change: 50.41, mean change: 2.05
    Dominant constraint: C3_RT_ch_limit (contribution 40.3%)

  u_RT:
    Maximum change: 1.00, mean change: 0.35
    Dominant constraint: C1_RT_PV_balance (contribution 29.4%)

[Improvement Suggestions]
  Showing top 82 of 82 suggestions

  🔴 [HIGH] C2_RT_dis_limit (sensitivity=0.709)
    Evidence: The actual scenario is additionally binding for 14 intervals (intervals [4, 5, 6, 10, 13, 15, 17, 18, 28, 29, 30, 31, 32, 35, 38, 44, 46]), indicating that forecast error hid the need for this constraint
    Evidence: Related forecast error: f_PV_DA, bias=+0.02, MAE=0.02
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked
    -> [Asymmetric constraint] f_PV_DA is systematically overestimated (bias +0.02); introduce an asymmetric margin in C2_RT_dis_limit to leave more buffer for overestimation

  🔴 [HIGH] C4_RT_dis_ramp_up (sensitivity=0.705)
    Evidence: The forecast scenario is additionally binding for 8 intervals (intervals [3, 5, 9, 12, 14, 16, 34, 37, 45]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: f_PV_DA, bias=+0.02, MAE=0.02
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error
    -> [Asymmetric constraint] f_PV_DA is systematically overestimated (bias +0.02); introduce an asymmetric margin in C4_RT_dis_ramp_up to leave more buffer for overestimation

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.697)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [0, 7, 15, 26, 35]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: f_PV_DA, bias=+0.02, MAE=0.02
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error
    -> [Asymmetric constraint] f_PV_DA is systematically overestimated (bias +0.02); introduce an asymmetric margin in C5_RT_ch_ramp_up to leave more buffer for overestimation

  🟡 [MEDIUM] C3_RT_ch_limit (sensitivity=0.682)
    Evidence: The forecast scenario is additionally binding for 20 intervals (intervals [1, 2, 4, 5, 6, 8, 10, 18, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 34, 35, 36, 46]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=+3.68, MAE=22.49
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +3.68); introduce an asymmetric margin in C3_RT_ch_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C4_DA_ch_limit (sensitivity=0.676)
    Evidence: The forecast scenario is additionally binding for 6 intervals (intervals [0, 1, 2, 3, 11, 12, 13, 14, 21]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_DA, bias=+6.59, MAE=18.75
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +6.59); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.647)
    Evidence: The forecast scenario is additionally binding for 8 intervals (intervals [4, 6, 10, 13, 15, 18, 31, 35, 46]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C3_DA_dis_limit (sensitivity=0.629)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [11, 12]), indicating that forecast error hid the need for this constraint
    Evidence: Maximum dual change is 67.2, mean dual change is 15.8, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+6.59, MAE=18.75
    -> [Tighten] Add a safety margin to C3_DA_dis_limit to prevent forecast error from causing the constraint to be overlooked
    -> [Objective improvement] Introduce a robustness penalty related to C3_DA_dis_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +6.59); introduce an asymmetric margin in C3_DA_dis_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C9_RT_POI_export (sensitivity=0.575)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [28, 30, 31]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C9_RT_POI_export moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_down (sensitivity=0.562)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [2, 8, 16, 24, 27, 37]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C8_DA_POI_export (sensitivity=0.432)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [12]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C8_DA_POI_export moderately to leave buffer against forecast error

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 1466.9, mean dual change is 1466.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 1466.9, mean dual change is 1466.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 1466.9, mean dual change is 1466.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 5213.3, mean dual change is 5213.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 5213.3, mean dual change is 5213.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 5213.3, mean dual change is 5213.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 5213.3, mean dual change is 5213.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 5213.3, mean dual change is 5213.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 5213.3, mean dual change is 5213.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 2452.3, mean dual change is 2452.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 2452.3, mean dual change is 2452.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 2452.3, mean dual change is 2452.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 1466.9, mean dual change is 1466.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 2452.3, mean dual change is 2452.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 18168.0, mean dual change is 18168.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 1466.9, mean dual change is 1466.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 1466.9, mean dual change is 1466.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 1466.9, mean dual change is 1466.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 1466.9, mean dual change is 1466.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 1466.9, mean dual change is 1466.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 1466.9, mean dual change is 1466.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 1466.9, mean dual change is 1466.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 1972.4, mean dual change is 1972.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 1972.4, mean dual change is 1972.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 1972.4, mean dual change is 1972.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 1972.4, mean dual change is 1972.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 1972.4, mean dual change is 1972.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 1972.4, mean dual change is 1972.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 1972.4, mean dual change is 1972.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 1972.4, mean dual change is 1972.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 1972.4, mean dual change is 1972.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 1972.4, mean dual change is 1972.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 1972.4, mean dual change is 1972.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 1972.4, mean dual change is 1972.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 1972.4, mean dual change is 1972.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 1972.4, mean dual change is 1972.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 1972.4, mean dual change is 1972.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 1972.4, mean dual change is 1972.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 1972.4, mean dual change is 1972.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 1972.4, mean dual change is 1972.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 1972.4, mean dual change is 1972.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 1972.4, mean dual change is 1972.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 1972.4, mean dual change is 1972.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 3363.5, mean dual change is 3363.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 3363.5, mean dual change is 3363.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 1972.4, mean dual change is 1972.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 3363.5, mean dual change is 3363.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 3363.5, mean dual change is 3363.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 3363.5, mean dual change is 3363.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 3363.5, mean dual change is 3363.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 3363.5, mean dual change is 3363.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 3363.5, mean dual change is 3363.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 3363.5, mean dual change is 3363.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 2453.1, mean dual change is 2453.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 2453.1, mean dual change is 2453.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 2453.1, mean dual change is 2453.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 1972.4, mean dual change is 1972.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 2453.1, mean dual change is 2453.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 2453.1, mean dual change is 2453.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 2453.1, mean dual change is 2453.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 2453.1, mean dual change is 2453.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 2453.1, mean dual change is 2453.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 2453.1, mean dual change is 2453.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 9478.8, mean dual change is 9478.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 1972.4, mean dual change is 1972.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 1972.4, mean dual change is 1972.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 1972.4, mean dual change is 1972.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 1972.4, mean dual change is 1972.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 1972.4, mean dual change is 1972.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C1_DA_PV_balance (sensitivity=0.309)
    Evidence: Maximum dual change is 77.4, mean dual change is 18.0, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+6.59, MAE=18.75
    -> [Objective improvement] Introduce a robustness penalty related to C1_DA_PV_balance in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +6.59); introduce an asymmetric margin in C1_DA_PV_balance to leave more buffer for overestimation

  🟢 [LOW] C10_RT_POI_import (sensitivity=0.305)
    Evidence: Related forecast error: lambda_DA, bias=+6.59, MAE=18.75
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +6.59); introduce an asymmetric margin in C10_RT_POI_import to leave more buffer for overestimation

  🟢 [LOW] C9_DA_POI_import (sensitivity=0.300)

[Overall Diagnosis]
  Highly sensitive constraints: ['C2_RT_dis_limit', 'C4_RT_dis_ramp_up']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+6.59) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250621 (|objective_diff|=39,839.47)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 94,368.05
  Actual scenario: 54,528.58
  Difference: -39,839.47 (-42.2%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C3_RT_ch_limit
      Sensitivity score: 0.710 | Priority: HIGH
      Dual change: max=27.60, mean=2.35
      Active-set change: +15 intervals
      Additional binding intervals in predicted scenario: [2, 4, 6, 9, 10, 11, 13, 20, 21, 22, 23, 24, 25, 26, 27, 28, 33, 35]
      Additional binding intervals in actual scenario: [15, 19, 38]
      Diagnosis: The forecast scenario is binding for 15 more intervals than the actual scenario; Additional binding intervals: [2, 4, 6, 9, 10, 11, 13, 20, 21, 22, 23, 24, 25, 26, 27, 28, 33, 35]

  [2] C4_RT_dis_ramp_up
      Sensitivity score: 0.683 | Priority: MEDIUM
      Dual change: max=20.86, mean=0.95
      Active-set change: +5 intervals
      Additional binding intervals in predicted scenario: [5, 9, 19, 24, 41]
      Diagnosis: The forecast scenario is binding for 5 more intervals than the actual scenario; Additional binding intervals: [5, 9, 19, 24, 41]

  [3] C5_RT_ch_ramp_down
      Sensitivity score: 0.681 | Priority: MEDIUM
      Dual change: max=20.21, mean=1.45
      Active-set change: +6 intervals
      Additional binding intervals in predicted scenario: [3, 8, 14, 28, 33, 35]
      Diagnosis: The forecast scenario is binding for 6 more intervals than the actual scenario; Additional binding intervals: [3, 8, 14, 28, 33, 35]

  [4] C2_RT_dis_limit
      Sensitivity score: 0.671 | Priority: MEDIUM
      Dual change: max=17.81, mean=2.02
      Active-set change: -7 intervals
      Additional binding intervals in predicted scenario: [38]
      Additional binding intervals in actual scenario: [4, 6, 9, 11, 20, 23, 25, 26]
      Diagnosis: The actual scenario is binding for 7 more intervals than the forecast scenario

  [5] C9_RT_POI_export
      Sensitivity score: 0.635 | Priority: MEDIUM
      Dual change: max=38.76, mean=4.32
      Active-set change: -3 intervals
      Additional binding intervals in predicted scenario: [26]
      Additional binding intervals in actual scenario: [31, 33, 35, 41]
      Diagnosis: The actual scenario is binding for 3 more intervals than the forecast scenario

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 9.40
    Dominant constraint: C1_DA_PV_balance (contribution 37.9%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 7.00
    Dominant constraint: C6_RT_SOC_dyn_12 (contribution 2.3%)

  SOC_DA:
    Maximum change: 0.27, mean change: 0.11
    Dominant constraint: C6_RT_SOC_dyn_12 (contribution 2.3%)

  P_PV_DA:
    Maximum change: 17.98, mean change: 2.64
    Dominant constraint: C8_DA_POI_export (contribution 16.8%)

  P_PV2B_DA:
    Maximum change: 15.61, mean change: 1.40
    Dominant constraint: C8_DA_POI_export (contribution 42.4%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C3_RT_ch_limit (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.17
    Dominant constraint: C1_DA_PV_balance (contribution 43.6%)

  P_dis_RT:
    Maximum change: 50.00, mean change: 7.81
    Dominant constraint: C1_DA_PV_balance (contribution 31.7%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 10.33
    Dominant constraint: C1_RT_PV_balance (contribution 28.9%)

  SOC_RT:
    Maximum change: 0.53, mean change: 0.16
    Dominant constraint: C1_RT_PV_balance (contribution 25.9%)

  P_PV_RT:
    Maximum change: 100.00, mean change: 10.04
    Dominant constraint: C1_RT_PV_balance (contribution 29.5%)

  P_PV2B_RT:
    Maximum change: 20.00, mean change: 2.33
    Dominant constraint: C1_RT_PV_balance (contribution 37.4%)

  P_curt_RT:
    Maximum change: 104.26, mean change: 7.09
    Dominant constraint: C1_RT_PV_balance (contribution 35.2%)

  u_RT:
    Maximum change: 1.00, mean change: 0.25
    Dominant constraint: C1_DA_PV_balance (contribution 27.6%)

[Improvement Suggestions]
  Showing top 84 of 84 suggestions

  🔴 [HIGH] C3_RT_ch_limit (sensitivity=0.710)
    Evidence: The forecast scenario is additionally binding for 15 intervals (intervals [2, 4, 6, 9, 10, 11, 13, 20, 21, 22, 23, 24, 25, 26, 27, 28, 33, 35]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=-12.29, MAE=26.19
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically underestimated (bias -12.29); introduce an asymmetric margin in C3_RT_ch_limit to leave more buffer for underestimation

  🟡 [MEDIUM] C4_RT_dis_ramp_up (sensitivity=0.683)
    Evidence: The forecast scenario is additionally binding for 5 intervals (intervals [5, 9, 19, 24, 41]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_down (sensitivity=0.681)
    Evidence: The forecast scenario is additionally binding for 6 intervals (intervals [3, 8, 14, 28, 33, 35]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=-12.29, MAE=26.19
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically underestimated (bias -12.29); introduce an asymmetric margin in C5_RT_ch_ramp_down to leave more buffer for underestimation

  🟡 [MEDIUM] C2_RT_dis_limit (sensitivity=0.671)
    Evidence: The actual scenario is additionally binding for 7 intervals (intervals [4, 6, 9, 11, 20, 23, 25, 26]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked

  🟡 [MEDIUM] C9_RT_POI_export (sensitivity=0.635)
    Evidence: The actual scenario is additionally binding for 3 intervals (intervals [31, 33, 35, 41]), indicating that forecast error hid the need for this constraint
    Evidence: Related forecast error: lambda_RT, bias=-12.29, MAE=26.19
    -> [Tighten] Add a safety margin to C9_RT_POI_export to prevent forecast error from causing the constraint to be overlooked
    -> [Asymmetric constraint] lambda_RT is systematically underestimated (bias -12.29); introduce an asymmetric margin in C9_RT_POI_export to leave more buffer for underestimation

  🟡 [MEDIUM] C4_DA_ch_limit (sensitivity=0.608)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [0, 1, 7, 10, 11]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_DA, bias=+6.15, MAE=13.12
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +6.15); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.561)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [1, 6, 15, 26]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.551)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [6, 11, 23]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C3_DA_dis_limit (sensitivity=0.494)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [14, 23]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: f_PV_RT, bias=+0.00, MAE=0.01
    -> [Relax] Relax the boundary of C3_DA_dis_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] f_PV_RT is systematically overestimated (bias +0.00); introduce an asymmetric margin in C3_DA_dis_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C8_DA_POI_export (sensitivity=0.460)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [12]), indicating that forecast error hid the need for this constraint
    Evidence: Related forecast error: lambda_DA, bias=+6.15, MAE=13.12
    -> [Tighten] Add a safety margin to C8_DA_POI_export to prevent forecast error from causing the constraint to be overlooked
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +6.15); introduce an asymmetric margin in C8_DA_POI_export to leave more buffer for overestimation

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 741.8, mean dual change is 741.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 741.8, mean dual change is 741.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 813.8, mean dual change is 813.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 1907.0, mean dual change is 1907.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 841.0, mean dual change is 841.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 841.0, mean dual change is 841.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 841.0, mean dual change is 841.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 841.0, mean dual change is 841.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 841.0, mean dual change is 841.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 841.0, mean dual change is 841.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 841.0, mean dual change is 841.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 841.0, mean dual change is 841.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 696.9, mean dual change is 696.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 841.0, mean dual change is 841.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 841.0, mean dual change is 841.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 841.0, mean dual change is 841.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 841.0, mean dual change is 841.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 696.9, mean dual change is 696.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 696.9, mean dual change is 696.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 696.9, mean dual change is 696.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 696.9, mean dual change is 696.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 813.8, mean dual change is 813.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 813.8, mean dual change is 813.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 813.8, mean dual change is 813.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 128.0, mean dual change is 128.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 128.0, mean dual change is 128.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 128.0, mean dual change is 128.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 128.0, mean dual change is 128.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 128.0, mean dual change is 128.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 128.0, mean dual change is 128.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 128.0, mean dual change is 128.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_47 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_47 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 128.0, mean dual change is 128.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 128.0, mean dual change is 128.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 128.0, mean dual change is 128.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 128.0, mean dual change is 128.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 128.0, mean dual change is 128.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C10_RT_POI_import (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [2, 13]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C10_RT_POI_import moderately to leave buffer against forecast error

  🟢 [LOW] C9_DA_POI_import (sensitivity=0.300)

[Overall Diagnosis]
  Highly sensitive constraints: ['C3_RT_ch_limit']; these constraints materially affect decisions under forecast error; lambda_RT has the largest systematic bias (-12.29) and is the main trigger of constraint sensitivity

[Top 150 Constraint Attribution Report Across Remaining Periods]
  Aggregated from 10 remaining periods; showing top 87 of 87 constraints by average sensitivity.

  [1] C2_RT_dis_limit
    Average sensitivity: 0.695 | Max sensitivity: 0.820 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=47.736, dual_mean=3.581, binding=7.200, slack_max_ratio=40406112.390, slack_mean_ratio=2097566.456
    Priority counts: HIGH=6, MEDIUM=4, LOW=0
    Representative diagnosis: The actual scenario is binding for 11 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin; High-priority improvement item
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [2] C4_RT_dis_ramp_up
    Average sensitivity: 0.688 | Max sensitivity: 1.000 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=45.428, dual_mean=2.068, binding=4.700, slack_max_ratio=45707171.153, slack_mean_ratio=4529064.248
    Priority counts: HIGH=4, MEDIUM=6, LOW=0
    Representative diagnosis: The forecast scenario is binding for 5 more intervals than the actual scenario; Additional binding intervals: [13, 16, 18, 22, 26, 36, 41, 43]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [3] C5_RT_ch_ramp_up
    Average sensitivity: 0.639 | Max sensitivity: 0.738 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=20.170, dual_mean=0.978, binding=5.700, slack_max_ratio=50629261.765, slack_mean_ratio=4699484.756
    Priority counts: HIGH=1, MEDIUM=9, LOW=0
    Representative diagnosis: The forecast scenario is binding for 9 more intervals than the actual scenario; Additional binding intervals: [0, 3, 6, 8, 10, 14, 17, 20, 40, 42]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [4] C3_RT_ch_limit
    Average sensitivity: 0.638 | Max sensitivity: 0.776 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=21.436, dual_mean=1.997, binding=10.700, slack_max_ratio=50000000.000, slack_mean_ratio=14553084.822
    Priority counts: HIGH=1, MEDIUM=9, LOW=0
    Representative diagnosis: The forecast scenario is binding for 9 more intervals than the actual scenario; Additional binding intervals: [1, 11, 14, 17, 19, 22, 23, 35, 36, 37, 40, 42, 44, 47]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [5] C5_RT_ch_ramp_down
    Average sensitivity: 0.637 | Max sensitivity: 0.679 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=18.179, dual_mean=0.759, binding=5.500, slack_max_ratio=45435543.436, slack_mean_ratio=4592021.737
    Priority counts: HIGH=0, MEDIUM=10, LOW=0
    Representative diagnosis: The forecast scenario is binding for 7 more intervals than the actual scenario; Additional binding intervals: [2, 5, 7, 18, 21, 41, 43]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [6] C4_DA_ch_limit
    Average sensitivity: 0.611 | Max sensitivity: 0.730 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=20.750, dual_mean=2.434, binding=5.100, slack_max_ratio=50000000.000, slack_mean_ratio=14986373.958
    Priority counts: HIGH=1, MEDIUM=9, LOW=0
    Representative diagnosis: The forecast scenario is binding for 7 more intervals than the actual scenario; Additional binding intervals: [1, 6, 8, 9, 11, 12, 13, 22, 23]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [7] C4_RT_dis_ramp_down
    Average sensitivity: 0.584 | Max sensitivity: 0.693 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=11.088, dual_mean=0.560, binding=4.400, slack_max_ratio=46397375.000, slack_mean_ratio=4291667.866
    Priority counts: HIGH=0, MEDIUM=10, LOW=0
    Representative diagnosis: The forecast scenario is binding for 6 more intervals than the actual scenario; Additional binding intervals: [14, 17, 24, 27, 37, 42, 44]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [8] C8_DA_POI_export
    Average sensitivity: 0.561 | Max sensitivity: 0.820 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=56.782, dual_mean=7.430, binding=0.700, slack_max_ratio=17395257.561, slack_mean_ratio=842634.070
    Priority counts: HIGH=2, MEDIUM=7, LOW=1
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [9] C3_DA_dis_limit
    Average sensitivity: 0.543 | Max sensitivity: 0.708 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=45.633, dual_mean=5.382, binding=1.000, slack_max_ratio=31702608.342, slack_mean_ratio=2254448.077
    Priority counts: HIGH=1, MEDIUM=8, LOW=1
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [10] C9_RT_POI_export
    Average sensitivity: 0.516 | Max sensitivity: 0.880 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=46.078, dual_mean=3.826, binding=1.200, slack_max_ratio=16769845.879, slack_mean_ratio=495310.503
    Priority counts: HIGH=2, MEDIUM=6, LOW=2
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [11] C10_RT_POI_import
    Average sensitivity: 0.420 | Max sensitivity: 0.603 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=0.083, dual_mean=0.002, binding=2.000, slack_max_ratio=56186108.436, slack_mean_ratio=2418895.807
    Priority counts: HIGH=0, MEDIUM=6, LOW=4
    Representative diagnosis: The actual scenario is binding for 2 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [12] C5_DA_SOC_dyn_0
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=884.565, dual_mean=884.565, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1301.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [13] C5_DA_SOC_dyn_1
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=884.565, dual_mean=884.565, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1301.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [14] C5_DA_SOC_dyn_10
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1475.445, dual_mean=1475.445, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1301.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [15] C5_DA_SOC_dyn_11
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1216.458, dual_mean=1216.458, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 3635.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [16] C5_DA_SOC_dyn_12
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1452.441, dual_mean=1452.441, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 3635.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [17] C5_DA_SOC_dyn_13
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1855.339, dual_mean=1855.339, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 4881.7, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [18] C5_DA_SOC_dyn_14
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1789.681, dual_mean=1789.681, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1754.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [19] C5_DA_SOC_dyn_15
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1770.136, dual_mean=1770.136, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1754.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [20] C5_DA_SOC_dyn_16
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1684.991, dual_mean=1684.991, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1754.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [21] C5_DA_SOC_dyn_17
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1760.085, dual_mean=1760.085, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1754.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [22] C5_DA_SOC_dyn_18
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1597.631, dual_mean=1597.631, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1754.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [23] C5_DA_SOC_dyn_19
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1597.631, dual_mean=1597.631, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1754.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [24] C5_DA_SOC_dyn_2
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1015.408, dual_mean=1015.408, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1301.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [25] C5_DA_SOC_dyn_20
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=2462.424, dual_mean=2462.424, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1754.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [26] C5_DA_SOC_dyn_21
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=3709.888, dual_mean=3709.888, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 8118.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [27] C5_DA_SOC_dyn_3
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1015.408, dual_mean=1015.408, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1301.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [28] C5_DA_SOC_dyn_4
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1015.408, dual_mean=1015.408, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1301.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [29] C5_DA_SOC_dyn_5
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1015.408, dual_mean=1015.408, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1301.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [30] C5_DA_SOC_dyn_6
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1015.408, dual_mean=1015.408, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1301.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [31] C5_DA_SOC_dyn_7
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1006.917, dual_mean=1006.917, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1301.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [32] C5_DA_SOC_dyn_8
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1039.277, dual_mean=1039.277, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1301.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [33] C5_DA_SOC_dyn_9
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1043.084, dual_mean=1043.084, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1301.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [34] C6_RT_SOC_dyn_15
    Average sensitivity: 0.397 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1461.122, dual_mean=1461.122, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 2053.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [35] C6_RT_SOC_dyn_16
    Average sensitivity: 0.397 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1461.122, dual_mean=1461.122, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 2053.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [36] C6_RT_SOC_dyn_17
    Average sensitivity: 0.397 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=2018.641, dual_mean=2018.641, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 5300.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [37] C6_RT_SOC_dyn_18
    Average sensitivity: 0.397 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1904.031, dual_mean=1904.031, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 5300.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [38] C6_RT_SOC_dyn_19
    Average sensitivity: 0.397 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1936.204, dual_mean=1936.204, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 5300.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [39] C6_RT_SOC_dyn_20
    Average sensitivity: 0.397 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1049.982, dual_mean=1049.982, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 496.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [40] C6_RT_SOC_dyn_26
    Average sensitivity: 0.397 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=916.989, dual_mean=916.989, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 163.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [41] C6_RT_SOC_dyn_27
    Average sensitivity: 0.397 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=916.989, dual_mean=916.989, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 163.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [42] C6_RT_SOC_dyn_28
    Average sensitivity: 0.397 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=916.989, dual_mean=916.989, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 163.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [43] C6_RT_SOC_dyn_29
    Average sensitivity: 0.397 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1160.884, dual_mean=1160.884, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 163.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [44] C6_RT_SOC_dyn_30
    Average sensitivity: 0.397 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1027.318, dual_mean=1027.318, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 163.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [45] C6_RT_SOC_dyn_31
    Average sensitivity: 0.397 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1225.799, dual_mean=1225.799, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 163.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [46] C6_RT_SOC_dyn_32
    Average sensitivity: 0.397 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1225.799, dual_mean=1225.799, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 163.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [47] C6_RT_SOC_dyn_33
    Average sensitivity: 0.397 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1225.799, dual_mean=1225.799, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 163.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [48] C6_RT_SOC_dyn_34
    Average sensitivity: 0.397 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1433.346, dual_mean=1433.346, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 2238.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [49] C6_RT_SOC_dyn_35
    Average sensitivity: 0.397 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1433.346, dual_mean=1433.346, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 2238.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [50] C6_RT_SOC_dyn_36
    Average sensitivity: 0.397 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1433.346, dual_mean=1433.346, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 2238.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [51] C6_RT_SOC_dyn_37
    Average sensitivity: 0.397 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1433.346, dual_mean=1433.346, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 2238.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [52] C6_RT_SOC_dyn_38
    Average sensitivity: 0.397 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=2051.822, dual_mean=2051.822, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 2238.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [53] C6_RT_SOC_dyn_39
    Average sensitivity: 0.397 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=2867.023, dual_mean=2867.023, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 10390.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [54] C6_RT_SOC_dyn_40
    Average sensitivity: 0.397 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=3322.708, dual_mean=3322.708, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 10390.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [55] C6_RT_SOC_dyn_41
    Average sensitivity: 0.397 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=3322.708, dual_mean=3322.708, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 10390.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [56] C6_RT_SOC_dyn_42
    Average sensitivity: 0.397 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=3322.708, dual_mean=3322.708, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 10390.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [57] C6_RT_SOC_dyn_43
    Average sensitivity: 0.397 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=2746.530, dual_mean=2746.530, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 10390.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [58] C6_RT_SOC_dyn_44
    Average sensitivity: 0.397 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=2746.530, dual_mean=2746.530, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 10390.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [59] C6_RT_SOC_dyn_45
    Average sensitivity: 0.397 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=2739.331, dual_mean=2739.331, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 10390.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [60] C6_RT_SOC_dyn_46
    Average sensitivity: 0.397 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=5455.701, dual_mean=5455.701, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 10390.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [61] C6_RT_SOC_dyn_21
    Average sensitivity: 0.392 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1012.010, dual_mean=1012.010, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 496.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [62] C6_RT_SOC_dyn_22
    Average sensitivity: 0.392 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1060.273, dual_mean=1060.273, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 496.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [63] C6_RT_SOC_dyn_23
    Average sensitivity: 0.392 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=809.573, dual_mean=809.573, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 496.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [64] C6_RT_SOC_dyn_24
    Average sensitivity: 0.392 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=913.797, dual_mean=913.797, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 163.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [65] C6_RT_SOC_dyn_25
    Average sensitivity: 0.392 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=913.797, dual_mean=913.797, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 163.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [66] C6_RT_SOC_dyn_0
    Average sensitivity: 0.383 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1365.308, dual_mean=1365.308, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1600.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [67] C6_RT_SOC_dyn_1
    Average sensitivity: 0.383 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1365.308, dual_mean=1365.308, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1600.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [68] C6_RT_SOC_dyn_10
    Average sensitivity: 0.383 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1051.315, dual_mean=1051.315, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1600.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [69] C6_RT_SOC_dyn_11
    Average sensitivity: 0.383 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1096.537, dual_mean=1096.537, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1600.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [70] C6_RT_SOC_dyn_12
    Average sensitivity: 0.383 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1096.537, dual_mean=1096.537, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1600.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [71] C6_RT_SOC_dyn_13
    Average sensitivity: 0.383 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1247.080, dual_mean=1247.080, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1600.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [72] C6_RT_SOC_dyn_14
    Average sensitivity: 0.383 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1292.390, dual_mean=1292.390, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 2053.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [73] C6_RT_SOC_dyn_2
    Average sensitivity: 0.383 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1207.257, dual_mean=1207.257, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1600.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [74] C6_RT_SOC_dyn_3
    Average sensitivity: 0.383 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1150.171, dual_mean=1150.171, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1600.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [75] C6_RT_SOC_dyn_4
    Average sensitivity: 0.383 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1150.171, dual_mean=1150.171, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1600.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [76] C6_RT_SOC_dyn_5
    Average sensitivity: 0.383 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1152.648, dual_mean=1152.648, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1600.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [77] C6_RT_SOC_dyn_6
    Average sensitivity: 0.383 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1152.648, dual_mean=1152.648, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1600.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [78] C6_RT_SOC_dyn_7
    Average sensitivity: 0.383 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1051.315, dual_mean=1051.315, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1600.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [79] C6_RT_SOC_dyn_8
    Average sensitivity: 0.383 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1051.315, dual_mean=1051.315, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1600.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [80] C6_RT_SOC_dyn_9
    Average sensitivity: 0.383 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=1051.315, dual_mean=1051.315, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1600.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [81] C9_DA_POI_import
    Average sensitivity: 0.366 | Max sensitivity: 0.540 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=0.000, dual_mean=0.000, binding=1.100, slack_max_ratio=48543999.218, slack_mean_ratio=4410728.072
    Priority counts: HIGH=0, MEDIUM=3, LOW=7
    Representative diagnosis: Low sensitivity
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [82] C5_DA_SOC_dyn_22
    Average sensitivity: 0.360 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=4963.622, dual_mean=4963.622, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 8118.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [83] C6_RT_SOC_dyn_47
    Average sensitivity: 0.317 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=4806.691, dual_mean=4806.691, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [84] C1_RT_PV_balance
    Average sensitivity: 0.178 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=56.077, dual_mean=8.400, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [85] C5_DA_SOC_dyn_23
    Average sensitivity: 0.160 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=2613.319, dual_mean=2613.319, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [86] C1_DA_PV_balance
    Average sensitivity: 0.154 | Max sensitivity: 0.232 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=38.488, dual_mean=10.580, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

  [87] C2_DA_PV_must_offer
    Average sensitivity: 0.001 | Max sensitivity: 0.012 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 24,747.13
    Average changes: dual_max=0.303, dual_mean=0.019, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250618', '20250629', '20250627', '20250620', '20250623']

============================================================
