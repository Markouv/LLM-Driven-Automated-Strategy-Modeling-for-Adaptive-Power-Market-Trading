
============================================================
Batch Attribution Analysis Report
============================================================

[Per-Period Objective Summary] (16 periods)
  20250615: objective_diff=-39,836.18, top_constraint=C3_DA_dis_limit, worst_forecast=lambda_DA
  20250616: objective_diff=-63,750.36, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_DA
  20250617: objective_diff=-11,040.50, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_DA
  20250618: objective_diff=-35,253.81, top_constraint=C8_DA_POI_export, worst_forecast=lambda_DA
  20250619: objective_diff=-35,131.14, top_constraint=C8_DA_POI_export, worst_forecast=lambda_DA
  20250620: objective_diff=-1,183.32, top_constraint=C8_DA_POI_export, worst_forecast=lambda_DA
  20250621: objective_diff=-13,432.86, top_constraint=C3_DA_dis_limit, worst_forecast=lambda_DA
  20250622: objective_diff=-56,716.99, top_constraint=C3_DA_dis_limit, worst_forecast=lambda_DA
  20250623: objective_diff=-71,450.05, top_constraint=C8_DA_POI_export, worst_forecast=lambda_DA
  20250624: objective_diff=-89,601.86, top_constraint=C4_RT_dis_ramp_up, worst_forecast=lambda_DA
  20250625: objective_diff=-37,474.88, top_constraint=C8_DA_POI_export, worst_forecast=lambda_DA
  20250626: objective_diff=-74,708.01, top_constraint=C3_DA_dis_limit, worst_forecast=lambda_DA
  20250627: objective_diff=-76,191.03, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_DA
  20250628: objective_diff=-126,221.03, top_constraint=C8_DA_POI_export, worst_forecast=lambda_DA
  20250629: objective_diff=-126,199.78, top_constraint=C3_DA_dis_limit, worst_forecast=lambda_DA
  20250630: objective_diff=-99,756.06, top_constraint=C3_DA_dis_limit, worst_forecast=lambda_DA

[Optimization Model Attribution Across Periods]

============================================================
Batch Attribution Summary
============================================================

[High-Frequency Sensitive Constraints Across Periods] (16 periods)

  C3_DA_dis_limit:
    Frequency: 16/16 (100.0%)
    Average sensitivity: 0.716
    Average dual change: 85.03
    Cumulative active-set change: 30 intervals

  C4_DA_ch_limit:
    Frequency: 16/16 (100.0%)
    Average sensitivity: 0.705
    Average dual change: 43.17
    Cumulative active-set change: 111 intervals

  C4_RT_dis_ramp_up:
    Frequency: 16/16 (100.0%)
    Average sensitivity: 0.653
    Average dual change: 31.48
    Cumulative active-set change: 83 intervals

  C5_RT_ch_ramp_up:
    Frequency: 16/16 (100.0%)
    Average sensitivity: 0.614
    Average dual change: 18.49
    Cumulative active-set change: 85 intervals

  C4_RT_dis_ramp_down:
    Frequency: 16/16 (100.0%)
    Average sensitivity: 0.595
    Average dual change: 9.14
    Cumulative active-set change: 78 intervals

[Objective Difference Statistics]
  Mean: -59871.74
  Standard deviation: 38321.74
  Max: -1183.32
  Min: -126221.03

[Batch Forecast Bias Summary]
  lambda_DA: avg_MAE=48.08, avg_RMSE=61.91, avg_MBE=+3.99, normal_ratio=0.31, heavy_tail_ratio=0.81, worst_grade=INVALID
  lambda_RT: avg_MAE=24.26, avg_RMSE=30.14, avg_MBE=-4.53, normal_ratio=0.88, heavy_tail_ratio=0.69, worst_grade=INVALID
  f_PV_DA: avg_MAE=0.04, avg_RMSE=0.07, avg_MBE=+0.04, normal_ratio=0.00, heavy_tail_ratio=1.00, worst_grade=INVALID
  f_PV_RT: avg_MAE=0.01, avg_RMSE=0.01, avg_MBE=+0.01, normal_ratio=0.00, heavy_tail_ratio=1.00, worst_grade=UNRELIABLE

[Pooled Forecast-vs-Actual Statistical Analysis Across All Periods]

[Forecast Error Statistics]
  f_PV_DA: MAE=0.04, bias=+0.04, MAPE=17.6%
  f_PV_RT: MAE=0.01, bias=+0.01, MAPE=6.8%
  lambda_DA: MAE=48.08, bias=+3.99, MAPE=106.6%
  lambda_RT: MAE=24.26, bias=-4.53, MAPE=56.3%

[Forecast-vs-Actual Bias Statistical Analysis]
  Features analyzed: 4
  Worst feature by RMSE: lambda_DA (RMSE=63.07)
  Non-normal features: ['f_PV_DA', 'f_PV_RT', 'lambda_DA', 'lambda_RT']
  Heavy-tail features: ['f_PV_DA', 'f_PV_RT', 'lambda_DA']
  Unreliable features: ['f_PV_DA', 'f_PV_RT', 'lambda_DA', 'lambda_RT']
  Showing top 4 of 4 feature bias reports

  [Feature] lambda_DA
    Accuracy: MAE=48.08, RMSE=63.07, MAPE=106.57%, MBE=+3.99, R2=-0.996
    Distribution: std=62.95, skew=+1.01, kurtosis=+2.04, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-76.99, P50=-2.80, P95=128.47, heavy_tail=True (extreme_ratio=5.47%)
    Temporal: serial_corr=True, trend=改善 (-52.32)
    Conditional: high_vol_mape=0.00%, calm_mape=106.57%, direction_acc=73.96%
    Usability: INVALID | The forecast is invalid and the arbitrage logic cannot be trusted. | Recommended action: Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.

  [Feature] lambda_RT
    Accuracy: MAE=24.26, RMSE=30.30, MAPE=56.28%, MBE=-4.53, R2=0.972
    Distribution: std=29.96, skew=+0.32, kurtosis=+0.36, Shapiro-Wilk检验 p=0.0014, normal=False
    Quantiles: P5=-51.66, P50=-6.57, P95=46.63, heavy_tail=False (extreme_ratio=3.91%)
    Temporal: serial_corr=True, trend=改善 (-24.75)
    Conditional: high_vol_mape=0.00%, calm_mape=56.28%, direction_acc=89.84%
    Usability: INVALID | The forecast is invalid and the arbitrage logic cannot be trusted. | Recommended action: Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.

  [Feature] f_PV_DA
    Accuracy: MAE=0.04, RMSE=0.07, MAPE=27.64%, MBE=+0.04, R2=0.925
    Distribution: std=0.06, skew=+1.14, kurtosis=+0.44, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-0.00, P50=0.00, P95=0.18, heavy_tail=True (extreme_ratio=14.58%)
    Temporal: serial_corr=True, trend=退化 (+2.50)
    Conditional: high_vol_mape=0.00%, calm_mape=17.63%, direction_acc=95.83%
    Usability: INVALID | The forecast is invalid, so constraint thresholds cannot be built reliably. | Recommended action: Switch to robust or interval-based constraints.

  [Feature] f_PV_RT
    Accuracy: MAE=0.01, RMSE=0.01, MAPE=10.25%, MBE=+0.01, R2=0.997
    Distribution: std=0.01, skew=+1.35, kurtosis=+2.92, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-0.00, P50=0.00, P95=0.03, heavy_tail=True (extreme_ratio=10.29%)
    Temporal: serial_corr=True, trend=稳定 (-1.71)
    Conditional: high_vol_mape=0.00%, calm_mape=6.75%, direction_acc=98.96%
    Usability: UNRELIABLE | Forecast error may trigger constraints incorrectly. | Recommended action: Use conservative constraints and add a 15% safety margin.

[Batch Summary Rows]

  Period: 20250615
    objective_pred: 51136
    objective_true: 11299.8
    objective_diff: -39836.2
    objective_diff_pct: -77.9
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 8
    top_sensitive_constraint: C3_DA_dis_limit
    top_sensitivity_score: 0.88
    total_binding_change: 89
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 54.93
    overall_diagnosis: Highly sensitive constraints: ['C3_DA_dis_limit', 'C4_DA_ch_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (-49.73) and is the main trigger of constraint sensitivity
    top1_constraint: C3_DA_dis_limit
    top1_sensitivity: 0.88
    top1_binding_change: -3
    top1_dual_max_change: 106.382
    top2_constraint: C4_DA_ch_limit
    top2_sensitivity: 0.831189
    top2_binding_change: 15
    top2_dual_max_change: 57.7973
    top3_constraint: C4_RT_dis_ramp_up
    top3_sensitivity: 0.683505
    top3_binding_change: 11
    top3_dual_max_change: 20.8763

  Period: 20250616
    objective_pred: 76849.7
    objective_true: 13099.4
    objective_diff: -63750.4
    objective_diff_pct: -82.95
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 8
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 0.789
    total_binding_change: 76
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 53.94
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit', 'C3_DA_dis_limit']; these constraints materially affect decisions under forecast error; lambda_RT has the largest systematic bias (-20.58) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 0.788647
    top1_binding_change: 13
    top1_dual_max_change: 47.1617
    top2_constraint: C3_DA_dis_limit
    top2_sensitivity: 0.76
    top2_binding_change: -1
    top2_dual_max_change: 160.51
    top3_constraint: C2_RT_dis_limit
    top3_sensitivity: 0.68958
    top3_binding_change: -13
    top3_dual_max_change: 22.395

  Period: 20250617
    objective_pred: 35760.1
    objective_true: 24719.6
    objective_diff: -11040.5
    objective_diff_pct: -30.87
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 8
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 0.989
    total_binding_change: 74
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 51.82
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit', 'C5_RT_ch_ramp_up']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (-51.41) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 0.989229
    top1_binding_change: 13
    top1_dual_max_change: 97.3071
    top2_constraint: C5_RT_ch_ramp_up
    top2_sensitivity: 0.714456
    top2_binding_change: 8
    top2_dual_max_change: 28.614
    top3_constraint: C2_RT_dis_limit
    top3_sensitivity: 0.686601
    top3_binding_change: -11
    top3_dual_max_change: 21.6503

  Period: 20250618
    objective_pred: 70057.3
    objective_true: 34803.5
    objective_diff: -35253.8
    objective_diff_pct: -50.32
    n_high_sensitivity_constraints: 4
    n_medium_sensitivity_constraints: 6
    top_sensitive_constraint: C8_DA_POI_export
    top_sensitivity_score: 0.82
    total_binding_change: 57
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 45.48
    overall_diagnosis: Highly sensitive constraints: ['C8_DA_POI_export', 'C2_RT_dis_limit', 'C4_DA_ch_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (-24.53) and is the main trigger of constraint sensitivity
    top1_constraint: C8_DA_POI_export
    top1_sensitivity: 0.82
    top1_binding_change: 2
    top1_dual_max_change: 183.726
    top2_constraint: C2_RT_dis_limit
    top2_sensitivity: 0.733277
    top2_binding_change: -8
    top2_dual_max_change: 33.3192
    top3_constraint: C4_DA_ch_limit
    top3_sensitivity: 0.724599
    top3_binding_change: 8
    top3_dual_max_change: 31.1498

  Period: 20250619
    objective_pred: 96178.5
    objective_true: 61047.4
    objective_diff: -35131.1
    objective_diff_pct: -36.53
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 8
    top_sensitive_constraint: C8_DA_POI_export
    top_sensitivity_score: 0.76
    total_binding_change: 52
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 48.64
    overall_diagnosis: Highly sensitive constraints: ['C8_DA_POI_export', 'C4_DA_ch_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (-24.42) and is the main trigger of constraint sensitivity
    top1_constraint: C8_DA_POI_export
    top1_sensitivity: 0.76
    top1_binding_change: -1
    top1_dual_max_change: 194.598
    top2_constraint: C4_DA_ch_limit
    top2_sensitivity: 0.736227
    top2_binding_change: 4
    top2_dual_max_change: 49.0567
    top3_constraint: C4_RT_dis_ramp_up
    top3_sensitivity: 0.6991
    top3_binding_change: 5
    top3_dual_max_change: 24.7751

  Period: 20250620
    objective_pred: 56445.3
    objective_true: 55261.9
    objective_diff: -1183.32
    objective_diff_pct: -2.1
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 10
    top_sensitive_constraint: C8_DA_POI_export
    top_sensitivity_score: 0.82
    total_binding_change: 72
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 46.28
    overall_diagnosis: Highly sensitive constraints: ['C8_DA_POI_export', 'C4_DA_ch_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (-36.05) and is the main trigger of constraint sensitivity
    top1_constraint: C8_DA_POI_export
    top1_sensitivity: 0.82
    top1_binding_change: -2
    top1_dual_max_change: 121.436
    top2_constraint: C4_DA_ch_limit
    top2_sensitivity: 0.740437
    top2_binding_change: 6
    top2_dual_max_change: 35.1093
    top3_constraint: C2_RT_dis_limit
    top3_sensitivity: 0.670619
    top3_binding_change: -10
    top3_dual_max_change: 17.6546

  Period: 20250621
    objective_pred: 67961.4
    objective_true: 54528.6
    objective_diff: -13432.9
    objective_diff_pct: -19.77
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 10
    top_sensitive_constraint: C3_DA_dis_limit
    top_sensitivity_score: 0.717
    total_binding_change: 53
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 39.33
    overall_diagnosis: Highly sensitive constraints: ['C3_DA_dis_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (-33.35) and is the main trigger of constraint sensitivity
    top1_constraint: C3_DA_dis_limit
    top1_sensitivity: 0.716839
    top1_binding_change: 3
    top1_dual_max_change: 59.2098
    top2_constraint: C3_RT_ch_limit
    top2_sensitivity: 0.687972
    top2_binding_change: 13
    top2_dual_max_change: 21.993
    top3_constraint: C5_RT_ch_ramp_down
    top3_sensitivity: 0.666905
    top3_binding_change: 6
    top3_dual_max_change: 16.7261

  Period: 20250622
    objective_pred: 108027
    objective_true: 51310.4
    objective_diff: -56717
    objective_diff_pct: -52.5
    n_high_sensitivity_constraints: 5
    n_medium_sensitivity_constraints: 5
    top_sensitive_constraint: C3_DA_dis_limit
    top_sensitivity_score: 0.94
    total_binding_change: 82
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 41.09
    overall_diagnosis: Highly sensitive constraints: ['C3_DA_dis_limit', 'C8_DA_POI_export', 'C4_DA_ch_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (-10.86) and is the main trigger of constraint sensitivity
    top1_constraint: C3_DA_dis_limit
    top1_sensitivity: 0.94
    top1_binding_change: -4
    top1_dual_max_change: 116.91
    top2_constraint: C8_DA_POI_export
    top2_sensitivity: 0.88
    top2_binding_change: 3
    top2_dual_max_change: 173.443
    top3_constraint: C4_DA_ch_limit
    top3_sensitivity: 0.773371
    top3_binding_change: 11
    top3_dual_max_change: 43.3428

  Period: 20250623
    objective_pred: 262968
    objective_true: 191518
    objective_diff: -71450.1
    objective_diff_pct: -27.17
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 11
    top_sensitive_constraint: C8_DA_POI_export
    top_sensitivity_score: 0.7
    total_binding_change: 22
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 35.48
    overall_diagnosis: lambda_DA has the largest systematic bias (+19.93) and is the main trigger of constraint sensitivity
    top1_constraint: C8_DA_POI_export
    top1_sensitivity: 0.7
    top1_binding_change: 0
    top1_dual_max_change: 128.369
    top2_constraint: C4_DA_ch_limit
    top2_sensitivity: 0.649069
    top2_binding_change: 4
    top2_dual_max_change: 27.2673
    top3_constraint: C3_RT_ch_limit
    top3_sensitivity: 0.603188
    top3_binding_change: 4
    top3_dual_max_change: 15.797

  Period: 20250624
    objective_pred: 313791
    objective_true: 224189
    objective_diff: -89601.9
    objective_diff_pct: -28.55
    n_high_sensitivity_constraints: 4
    n_medium_sensitivity_constraints: 6
    top_sensitive_constraint: C4_RT_dis_ramp_up
    top_sensitivity_score: 0.94
    total_binding_change: 22
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 48.31
    overall_diagnosis: Highly sensitive constraints: ['C4_RT_dis_ramp_up', 'C9_RT_POI_export', 'C3_DA_dis_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+35.02) and is the main trigger of constraint sensitivity
    top1_constraint: C4_RT_dis_ramp_up
    top1_sensitivity: 0.94
    top1_binding_change: 4
    top1_dual_max_change: 212.714
    top2_constraint: C9_RT_POI_export
    top2_sensitivity: 0.82
    top2_binding_change: -2
    top2_dual_max_change: 199.996
    top3_constraint: C3_DA_dis_limit
    top3_sensitivity: 0.808316
    top3_binding_change: 2
    top3_dual_max_change: 97.079

  Period: 20250625
    objective_pred: 199062
    objective_true: 161587
    objective_diff: -37474.9
    objective_diff_pct: -18.83
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 9
    top_sensitive_constraint: C8_DA_POI_export
    top_sensitivity_score: 0.76
    total_binding_change: 19
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 42.81
    overall_diagnosis: Highly sensitive constraints: ['C8_DA_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+24.39) and is the main trigger of constraint sensitivity
    top1_constraint: C8_DA_POI_export
    top1_sensitivity: 0.76
    top1_binding_change: -1
    top1_dual_max_change: 114.32
    top2_constraint: C5_RT_ch_ramp_down
    top2_sensitivity: 0.605022
    top2_binding_change: 3
    top2_dual_max_change: 31.2555
    top3_constraint: C2_RT_dis_limit
    top3_sensitivity: 0.578504
    top3_binding_change: -3
    top3_dual_max_change: 24.626

  Period: 20250626
    objective_pred: 127540
    objective_true: 52831.8
    objective_diff: -74708
    objective_diff_pct: -58.58
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 9
    top_sensitive_constraint: C3_DA_dis_limit
    top_sensitivity_score: 0.82
    total_binding_change: 68
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 44.23
    overall_diagnosis: Highly sensitive constraints: ['C3_DA_dis_limit', 'C4_DA_ch_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+27.37) and is the main trigger of constraint sensitivity
    top1_constraint: C3_DA_dis_limit
    top1_sensitivity: 0.82
    top1_binding_change: 2
    top1_dual_max_change: 104.649
    top2_constraint: C4_DA_ch_limit
    top2_sensitivity: 0.749121
    top2_binding_change: 10
    top2_dual_max_change: 37.2802
    top3_constraint: C8_DA_POI_export
    top3_sensitivity: 0.7
    top3_binding_change: 0
    top3_dual_max_change: 178.664

  Period: 20250627
    objective_pred: 88880.5
    objective_true: 12689.5
    objective_diff: -76191
    objective_diff_pct: -85.72
    n_high_sensitivity_constraints: 4
    n_medium_sensitivity_constraints: 5
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 0.788
    total_binding_change: 68
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 47.81
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit', 'C3_DA_dis_limit', 'C3_RT_ch_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+45.12) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 0.788082
    top1_binding_change: 10
    top1_dual_max_change: 47.0206
    top2_constraint: C3_DA_dis_limit
    top2_sensitivity: 0.76
    top2_binding_change: -1
    top2_dual_max_change: 116.73
    top3_constraint: C3_RT_ch_limit
    top3_sensitivity: 0.744317
    top3_binding_change: 18
    top3_dual_max_change: 36.0793

  Period: 20250628
    objective_pred: 176628
    objective_true: 50407.1
    objective_diff: -126221
    objective_diff_pct: -71.46
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 8
    top_sensitive_constraint: C8_DA_POI_export
    top_sensitivity_score: 0.88
    total_binding_change: 48
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 56.6
    overall_diagnosis: Highly sensitive constraints: ['C8_DA_POI_export', 'C2_RT_dis_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+53.83) and is the main trigger of constraint sensitivity
    top1_constraint: C8_DA_POI_export
    top1_sensitivity: 0.88
    top1_binding_change: 3
    top1_dual_max_change: 241.662
    top2_constraint: C2_RT_dis_limit
    top2_sensitivity: 0.705188
    top2_binding_change: -7
    top2_dual_max_change: 26.2969
    top3_constraint: C3_RT_ch_limit
    top3_sensitivity: 0.696988
    top3_binding_change: 15
    top3_dual_max_change: 24.2471

  Period: 20250629
    objective_pred: 183161
    objective_true: 56961.3
    objective_diff: -126200
    objective_diff_pct: -68.9
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 8
    top_sensitive_constraint: C3_DA_dis_limit
    top_sensitivity_score: 0.76
    total_binding_change: 23
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 60.44
    overall_diagnosis: Highly sensitive constraints: ['C3_DA_dis_limit', 'C8_DA_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+57.47) and is the main trigger of constraint sensitivity
    top1_constraint: C3_DA_dis_limit
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 107.955
    top2_constraint: C8_DA_POI_export
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 330.528
    top3_constraint: C4_RT_dis_ramp_up
    top3_sensitivity: 0.606788
    top3_binding_change: 4
    top3_dual_max_change: 16.6971

  Period: 20250630
    objective_pred: 163487
    objective_true: 63730.5
    objective_diff: -99756.1
    objective_diff_pct: -61.02
    n_high_sensitivity_constraints: 5
    n_medium_sensitivity_constraints: 4
    top_sensitive_constraint: C3_DA_dis_limit
    top_sensitivity_score: 0.82
    total_binding_change: 40
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 52.04
    overall_diagnosis: Highly sensitive constraints: ['C3_DA_dis_limit', 'C2_RT_dis_limit', 'C8_DA_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+49.12) and is the main trigger of constraint sensitivity
    top1_constraint: C3_DA_dis_limit
    top1_sensitivity: 0.82
    top1_binding_change: -2
    top1_dual_max_change: 101.349
    top2_constraint: C2_RT_dis_limit
    top2_sensitivity: 0.777406
    top2_binding_change: -6
    top2_dual_max_change: 44.3516
    top3_constraint: C8_DA_POI_export
    top3_sensitivity: 0.76
    top3_binding_change: 1
    top3_dual_max_change: 221.178

[Detailed Attribution Reports for Top 6 Objective-Impact Periods]

------------------------------------------------------------
Detailed Attribution Report for Period 20250628 (|objective_diff|=126,221.03)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 176,628.09
  Actual scenario: 50,407.06
  Difference: -126,221.03 (-71.5%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C8_DA_POI_export
      Sensitivity score: 0.880 | Priority: HIGH
      Dual change: max=241.66, mean=35.74
      Active-set change: +3 intervals
      Additional binding intervals in predicted scenario: [12, 13, 14]
      Diagnosis: Maximum dual change is 241.7, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 3 more intervals than the actual scenario; Additional binding intervals: [12, 13, 14]

  [2] C2_RT_dis_limit
      Sensitivity score: 0.705 | Priority: HIGH
      Dual change: max=26.30, mean=3.00
      Active-set change: -7 intervals
      Additional binding intervals in predicted scenario: [36, 37, 39, 40, 47]
      Additional binding intervals in actual scenario: [11, 12, 15, 17, 21, 23, 25, 27, 29, 30, 31, 32]
      Diagnosis: The actual scenario is binding for 7 more intervals than the forecast scenario

  [3] C3_RT_ch_limit
      Sensitivity score: 0.697 | Priority: MEDIUM
      Dual change: max=24.25, mean=2.69
      Active-set change: +15 intervals
      Additional binding intervals in predicted scenario: [2, 3, 11, 12, 13, 14, 15, 17, 19, 21, 23, 24, 25, 26, 27, 29, 30, 31, 32]
      Additional binding intervals in actual scenario: [9, 36, 37, 40]
      Diagnosis: The forecast scenario is binding for 15 more intervals than the actual scenario; Additional binding intervals: [2, 3, 11, 12, 13, 14, 15, 17, 19, 21, 23, 24, 25, 26, 27, 29, 30, 31, 32]

  [4] C5_RT_ch_ramp_up
      Sensitivity score: 0.652 | Priority: MEDIUM
      Dual change: max=42.96, mean=1.18
      Active-set change: +3 intervals
      Additional binding intervals in predicted scenario: [15, 17, 23, 25]
      Additional binding intervals in actual scenario: [3]
      Diagnosis: The forecast scenario is binding for 3 more intervals than the actual scenario; Additional binding intervals: [15, 17, 23, 25]

  [5] C4_RT_dis_ramp_down
      Sensitivity score: 0.650 | Priority: MEDIUM
      Dual change: max=12.56, mean=0.27
      Active-set change: +5 intervals
      Additional binding intervals in predicted scenario: [15, 17, 21, 23, 25]
      Diagnosis: The forecast scenario is binding for 5 more intervals than the actual scenario; Additional binding intervals: [15, 17, 21, 23, 25]

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 15.91
    Dominant constraint: C1_DA_PV_balance (contribution 34.0%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 3.87
    Dominant constraint: C8_DA_POI_export (contribution 33.6%)

  SOC_DA:
    Maximum change: 0.83, mean change: 0.29
    Dominant constraint: C8_DA_POI_export (contribution 47.5%)

  P_PV_DA:
    Maximum change: 27.00, mean change: 7.65
    Dominant constraint: C8_DA_POI_export (contribution 9.7%)

  P_PV2B_DA:
    Maximum change: 25.03, mean change: 2.57
    Dominant constraint: C8_DA_POI_export (contribution 84.5%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C8_DA_POI_export (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.58
    Dominant constraint: C8_DA_POI_export (contribution 52.6%)

  P_dis_RT:
    Maximum change: 50.00, mean change: 8.44
    Dominant constraint: C8_DA_POI_export (contribution 40.6%)

  P_ch_RT:
    Maximum change: 46.12, mean change: 8.57
    Dominant constraint: C5_DA_SOC_dyn_23 (contribution 4.2%)

  SOC_RT:
    Maximum change: 0.42, mean change: 0.19
    Dominant constraint: C5_DA_SOC_dyn_23 (contribution 4.1%)

  P_PV_RT:
    Maximum change: 52.81, mean change: 4.04
    Dominant constraint: C5_DA_SOC_dyn_23 (contribution 3.9%)

  P_PV2B_RT:
    Maximum change: 42.46, mean change: 2.22
    Dominant constraint: C8_DA_POI_export (contribution 37.7%)

  P_curt_RT:
    Maximum change: 36.28, mean change: 0.76
    Dominant constraint: C3_RT_ch_limit (contribution 50.7%)

  u_RT:
    Maximum change: 1.00, mean change: 0.38
    Dominant constraint: C8_DA_POI_export (contribution 31.8%)

[Improvement Suggestions]
  Showing top 84 of 84 suggestions

  🔴 [HIGH] C8_DA_POI_export (sensitivity=0.880)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [12, 13, 14]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 241.7, mean dual change is 35.7, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+53.83, MAE=56.60
    -> [Relax] Relax the boundary of C8_DA_POI_export moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C8_DA_POI_export in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +53.83); introduce an asymmetric margin in C8_DA_POI_export to leave more buffer for overestimation

  🔴 [HIGH] C2_RT_dis_limit (sensitivity=0.705)
    Evidence: The actual scenario is additionally binding for 7 intervals (intervals [11, 12, 15, 17, 21, 23, 25, 27, 29, 30, 31, 32]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked

  🟡 [MEDIUM] C3_RT_ch_limit (sensitivity=0.697)
    Evidence: The forecast scenario is additionally binding for 15 intervals (intervals [2, 3, 11, 12, 13, 14, 15, 17, 19, 21, 23, 24, 25, 26, 27, 29, 30, 31, 32]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.652)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [15, 17, 23, 25]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.650)
    Evidence: The forecast scenario is additionally binding for 5 intervals (intervals [15, 17, 21, 23, 25]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C4_RT_dis_ramp_up (sensitivity=0.627)
    Evidence: The forecast scenario is additionally binding for 6 intervals (intervals [12, 16, 20, 22, 24, 41]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_down (sensitivity=0.551)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [9, 16, 20, 24, 26]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C4_DA_ch_limit (sensitivity=0.530)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [3, 7, 9, 10, 11, 12, 14, 23]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_DA, bias=+53.83, MAE=56.60
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +53.83); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C3_DA_dis_limit (sensitivity=0.488)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [15, 16, 17, 18, 19, 20]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: f_PV_RT, bias=+0.01, MAE=0.01
    -> [Relax] Relax the boundary of C3_DA_dis_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] f_PV_RT is systematically overestimated (bias +0.01); introduce an asymmetric margin in C3_DA_dis_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C9_RT_POI_export (sensitivity=0.483)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [29, 30, 31, 32]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: f_PV_RT, bias=+0.01, MAE=0.01
    -> [Relax] Relax the boundary of C9_RT_POI_export moderately to leave buffer against forecast error
    -> [Asymmetric constraint] f_PV_RT is systematically overestimated (bias +0.01); introduce an asymmetric margin in C9_RT_POI_export to leave more buffer for overestimation

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 5342.8, mean dual change is 5342.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 5342.8, mean dual change is 5342.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 7100.1, mean dual change is 7100.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 7100.1, mean dual change is 7100.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 7100.1, mean dual change is 7100.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 4755.4, mean dual change is 4755.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 4755.4, mean dual change is 4755.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 2801.3, mean dual change is 2801.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 2801.3, mean dual change is 2801.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 2801.3, mean dual change is 2801.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 2801.3, mean dual change is 2801.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 2801.3, mean dual change is 2801.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 5342.8, mean dual change is 5342.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 2801.3, mean dual change is 2801.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 2801.3, mean dual change is 2801.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 2801.3, mean dual change is 2801.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 11248.3, mean dual change is 11248.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 5342.8, mean dual change is 5342.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 5342.8, mean dual change is 5342.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 5342.8, mean dual change is 5342.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 5342.8, mean dual change is 5342.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 5342.8, mean dual change is 5342.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 5342.8, mean dual change is 5342.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 7100.1, mean dual change is 7100.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 2821.0, mean dual change is 2821.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 2821.0, mean dual change is 2821.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 2821.0, mean dual change is 2821.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 4495.7, mean dual change is 4495.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 4495.7, mean dual change is 4495.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 4495.7, mean dual change is 4495.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 4495.7, mean dual change is 4495.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 4495.7, mean dual change is 4495.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 4495.7, mean dual change is 4495.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 4495.7, mean dual change is 4495.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 4495.7, mean dual change is 4495.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 4495.7, mean dual change is 4495.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 2821.0, mean dual change is 2821.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 4495.7, mean dual change is 4495.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 4495.7, mean dual change is 4495.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 4495.7, mean dual change is 4495.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 4495.7, mean dual change is 4495.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 4495.7, mean dual change is 4495.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 4495.7, mean dual change is 4495.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 4495.7, mean dual change is 4495.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 4495.7, mean dual change is 4495.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 4495.7, mean dual change is 4495.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 4495.7, mean dual change is 4495.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 2821.0, mean dual change is 2821.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 4495.7, mean dual change is 4495.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 4495.7, mean dual change is 4495.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 4495.7, mean dual change is 4495.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 1146.3, mean dual change is 1146.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 1146.3, mean dual change is 1146.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 1146.3, mean dual change is 1146.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 1146.3, mean dual change is 1146.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 1146.3, mean dual change is 1146.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 1146.3, mean dual change is 1146.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 1146.3, mean dual change is 1146.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 2821.0, mean dual change is 2821.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 1146.3, mean dual change is 1146.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 1146.3, mean dual change is 1146.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 1146.3, mean dual change is 1146.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 1146.3, mean dual change is 1146.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 1146.3, mean dual change is 1146.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 1146.3, mean dual change is 1146.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 1146.3, mean dual change is 1146.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_47 (sensitivity=0.400)
    Evidence: Maximum dual change is 1146.3, mean dual change is 1146.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_47 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 2821.0, mean dual change is 2821.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 2821.0, mean dual change is 2821.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 2821.0, mean dual change is 2821.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 2821.0, mean dual change is 2821.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 2821.0, mean dual change is 2821.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C10_RT_POI_import (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [2, 3]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C10_RT_POI_import moderately to leave buffer against forecast error

  🟢 [LOW] C9_DA_POI_import (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [7]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C9_DA_POI_import moderately to leave buffer against forecast error

[Overall Diagnosis]
  Highly sensitive constraints: ['C8_DA_POI_export', 'C2_RT_dis_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+53.83) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250629 (|objective_diff|=126,199.78)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 183,161.09
  Actual scenario: 56,961.31
  Difference: -126,199.78 (-68.9%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C3_DA_dis_limit
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=107.96, mean=10.18
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [14, 18, 19, 20]
      Additional binding intervals in actual scenario: [1, 3, 12]
      Diagnosis: Maximum dual change is 108.0, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [14, 18, 19, 20]

  [2] C8_DA_POI_export
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=330.53, mean=41.76
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [12, 13]
      Additional binding intervals in actual scenario: [15]
      Diagnosis: Maximum dual change is 330.5, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [12, 13]

  [3] C4_RT_dis_ramp_up
      Sensitivity score: 0.607 | Priority: MEDIUM
      Dual change: max=16.70, mean=0.92
      Active-set change: +4 intervals
      Additional binding intervals in predicted scenario: [8, 13, 15, 22, 46]
      Additional binding intervals in actual scenario: [24]
      Diagnosis: The forecast scenario is binding for 4 more intervals than the actual scenario; Additional binding intervals: [8, 13, 15, 22, 46]

  [4] C9_RT_POI_export
      Sensitivity score: 0.605 | Priority: MEDIUM
      Dual change: max=46.15, mean=5.24
      Active-set change: -2 intervals
      Additional binding intervals in actual scenario: [25, 29]
      Diagnosis: The actual scenario is binding for 2 more intervals than the forecast scenario

  [5] C10_RT_POI_import
      Sensitivity score: 0.603 | Priority: MEDIUM
      Dual change: max=0.83, mean=0.02
      Active-set change: -5 intervals
      Additional binding intervals in predicted scenario: [7]
      Additional binding intervals in actual scenario: [3, 4, 5, 10, 12, 21]
      Diagnosis: The actual scenario is binding for 5 more intervals than the forecast scenario

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 10.64
    Dominant constraint: C8_DA_POI_export (contribution 39.1%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 11.22
    Dominant constraint: C5_DA_SOC_dyn_0 (contribution 8.2%)

  SOC_DA:
    Maximum change: 0.79, mean change: 0.27
    Dominant constraint: C5_DA_SOC_dyn_0 (contribution 8.1%)

  P_PV_DA:
    Maximum change: 27.00, mean change: 7.08
    Dominant constraint: C8_DA_POI_export (contribution 16.7%)

  P_PV2B_DA:
    Maximum change: 41.93, mean change: 4.52
    Dominant constraint: C8_DA_POI_export (contribution 55.9%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C3_DA_dis_limit (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.38
    Dominant constraint: C8_DA_POI_export (contribution 63.8%)

  P_dis_RT:
    Maximum change: 50.00, mean change: 9.60
    Dominant constraint: C8_DA_POI_export (contribution 54.4%)

  P_ch_RT:
    Maximum change: 44.59, mean change: 10.11
    Dominant constraint: C8_DA_POI_export (contribution 47.6%)

  SOC_RT:
    Maximum change: 0.86, mean change: 0.36
    Dominant constraint: C8_DA_POI_export (contribution 48.8%)

  P_PV_RT:
    Maximum change: 53.36, mean change: 4.70
    Dominant constraint: C8_DA_POI_export (contribution 20.8%)

  P_PV2B_RT:
    Maximum change: 50.00, mean change: 4.71
    Dominant constraint: C1_DA_PV_balance (contribution 26.8%)

  P_curt_RT:
    Maximum change: 20.26, mean change: 0.42
    Dominant constraint: C1_DA_PV_balance (contribution 45.9%)

  u_RT:
    Maximum change: 1.00, mean change: 0.23
    Dominant constraint: C8_DA_POI_export (contribution 61.6%)

[Improvement Suggestions]
  Showing top 85 of 85 suggestions

  🔴 [HIGH] C3_DA_dis_limit (sensitivity=0.760)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [14, 18, 19, 20]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 108.0, mean dual change is 10.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of C3_DA_dis_limit moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C3_DA_dis_limit in the objective to reduce sensitivity to forecast error

  🔴 [HIGH] C8_DA_POI_export (sensitivity=0.760)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [12, 13]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 330.5, mean dual change is 41.8, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+57.47, MAE=60.44
    -> [Relax] Relax the boundary of C8_DA_POI_export moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C8_DA_POI_export in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +57.47); introduce an asymmetric margin in C8_DA_POI_export to leave more buffer for overestimation

  🟡 [MEDIUM] C4_RT_dis_ramp_up (sensitivity=0.607)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [8, 13, 15, 22, 46]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C9_RT_POI_export (sensitivity=0.605)
    Evidence: The actual scenario is additionally binding for 2 intervals (intervals [25, 29]), indicating that forecast error hid the need for this constraint
    Evidence: Related forecast error: lambda_RT, bias=+16.50, MAE=26.86
    -> [Tighten] Add a safety margin to C9_RT_POI_export to prevent forecast error from causing the constraint to be overlooked
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +16.50); introduce an asymmetric margin in C9_RT_POI_export to leave more buffer for overestimation

  🟡 [MEDIUM] C10_RT_POI_import (sensitivity=0.603)
    Evidence: The actual scenario is additionally binding for 5 intervals (intervals [3, 4, 5, 10, 12, 21]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C10_RT_POI_import to prevent forecast error from causing the constraint to be overlooked

  🟡 [MEDIUM] C4_DA_ch_limit (sensitivity=0.570)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [0, 1, 2, 3, 9, 10, 11, 12, 15]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.543)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [9, 14, 23, 43]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.499)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [3, 5, 10, 18, 20]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_down (sensitivity=0.451)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [4, 8, 12, 19, 22]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C3_RT_ch_limit (sensitivity=0.410)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [7, 9, 13, 14, 15, 16, 22, 23, 27, 28, 29]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error

  🟢 [LOW] C1_DA_PV_balance (sensitivity=0.400)
    Evidence: Maximum dual change is 109.6, mean dual change is 20.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C1_DA_PV_balance in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 12415.7, mean dual change is 12415.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 12415.7, mean dual change is 12415.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 1702.2, mean dual change is 1702.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 1702.2, mean dual change is 1702.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 1702.2, mean dual change is 1702.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 301.4, mean dual change is 301.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 301.4, mean dual change is 301.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 301.4, mean dual change is 301.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 301.4, mean dual change is 301.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 301.4, mean dual change is 301.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 301.4, mean dual change is 301.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 301.4, mean dual change is 301.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 5601.1, mean dual change is 5601.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 301.4, mean dual change is 301.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 301.4, mean dual change is 301.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 301.4, mean dual change is 301.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 301.4, mean dual change is 301.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 5601.1, mean dual change is 5601.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 1702.2, mean dual change is 1702.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 1702.2, mean dual change is 1702.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 1702.2, mean dual change is 1702.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 1702.2, mean dual change is 1702.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 1702.2, mean dual change is 1702.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 1702.2, mean dual change is 1702.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 3110.5, mean dual change is 3110.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 3110.5, mean dual change is 3110.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 3110.5, mean dual change is 3110.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 3110.5, mean dual change is 3110.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 3110.5, mean dual change is 3110.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 3110.5, mean dual change is 3110.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 3110.5, mean dual change is 3110.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 3110.5, mean dual change is 3110.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 3110.5, mean dual change is 3110.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 2612.8, mean dual change is 2612.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 2612.8, mean dual change is 2612.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 2431.3, mean dual change is 2431.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 3110.5, mean dual change is 3110.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 2431.3, mean dual change is 2431.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 2431.3, mean dual change is 2431.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 2431.3, mean dual change is 2431.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 2431.3, mean dual change is 2431.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 1055.7, mean dual change is 1055.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 1055.7, mean dual change is 1055.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 1055.7, mean dual change is 1055.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 1055.7, mean dual change is 1055.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 1055.7, mean dual change is 1055.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 1055.7, mean dual change is 1055.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 3110.5, mean dual change is 3110.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 1055.7, mean dual change is 1055.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 1055.7, mean dual change is 1055.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 1055.7, mean dual change is 1055.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 1055.7, mean dual change is 1055.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 1055.7, mean dual change is 1055.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 1055.7, mean dual change is 1055.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 1055.7, mean dual change is 1055.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 1055.7, mean dual change is 1055.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 1055.7, mean dual change is 1055.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 1055.7, mean dual change is 1055.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 3110.5, mean dual change is 3110.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 1055.7, mean dual change is 1055.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 1055.7, mean dual change is 1055.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 1055.7, mean dual change is 1055.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 1055.7, mean dual change is 1055.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 1055.7, mean dual change is 1055.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 1055.7, mean dual change is 1055.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 1055.7, mean dual change is 1055.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_47 (sensitivity=0.400)
    Evidence: Maximum dual change is 1055.7, mean dual change is 1055.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_47 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 3110.5, mean dual change is 3110.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 3110.5, mean dual change is 3110.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 3110.5, mean dual change is 3110.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 3110.5, mean dual change is 3110.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 3110.5, mean dual change is 3110.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C2_RT_dis_limit (sensitivity=0.377)
    Evidence: Related forecast error: lambda_RT, bias=+16.50, MAE=26.86
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +16.50); introduce an asymmetric margin in C2_RT_dis_limit to leave more buffer for overestimation

  🟢 [LOW] C9_DA_POI_import (sensitivity=0.300)

[Overall Diagnosis]
  Highly sensitive constraints: ['C3_DA_dis_limit', 'C8_DA_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+57.47) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250630 (|objective_diff|=99,756.06)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 163,486.53
  Actual scenario: 63,730.47
  Difference: -99,756.06 (-61.0%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C3_DA_dis_limit
      Sensitivity score: 0.820 | Priority: HIGH
      Dual change: max=101.35, mean=10.24
      Active-set change: -2 intervals
      Additional binding intervals in predicted scenario: [14]
      Additional binding intervals in actual scenario: [1, 12, 22]
      Diagnosis: Maximum dual change is 101.3, indicating that forecast error materially changed the marginal value of this constraint; The actual scenario is binding for 2 more intervals than the forecast scenario

  [2] C2_RT_dis_limit
      Sensitivity score: 0.777 | Priority: HIGH
      Dual change: max=44.35, mean=2.76
      Active-set change: -6 intervals
      Additional binding intervals in predicted scenario: [22, 29, 44, 47]
      Additional binding intervals in actual scenario: [2, 8, 13, 18, 21, 23, 39, 41, 43, 45]
      Diagnosis: The actual scenario is binding for 6 more intervals than the forecast scenario

  [3] C8_DA_POI_export
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=221.18, mean=25.98
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [12, 13]
      Additional binding intervals in actual scenario: [14]
      Diagnosis: Maximum dual change is 221.2, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [12, 13]

  [4] C4_RT_dis_ramp_up
      Sensitivity score: 0.712 | Priority: HIGH
      Dual change: max=43.02, mean=2.06
      Active-set change: +4 intervals
      Additional binding intervals in predicted scenario: [1, 7, 12, 17, 20, 22, 42]
      Additional binding intervals in actual scenario: [21, 24, 43]
      Diagnosis: The forecast scenario is binding for 4 more intervals than the actual scenario; Additional binding intervals: [1, 7, 12, 17, 20, 22, 42]

  [5] C3_RT_ch_limit
      Sensitivity score: 0.702 | Priority: HIGH
      Dual change: max=25.52, mean=2.10
      Active-set change: +5 intervals
      Additional binding intervals in predicted scenario: [2, 5, 6, 10, 11, 16, 18, 21, 23, 41, 43, 45]
      Additional binding intervals in actual scenario: [7, 9, 12, 14, 22, 29, 47]
      Diagnosis: The forecast scenario is binding for 5 more intervals than the actual scenario; Additional binding intervals: [2, 5, 6, 10, 11, 16, 18, 21, 23, 41, 43, 45]

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 12.91
    Dominant constraint: C1_DA_PV_balance (contribution 46.7%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 15.11
    Dominant constraint: C5_DA_SOC_dyn_22 (contribution 9.0%)

  SOC_DA:
    Maximum change: 0.95, mean change: 0.37
    Dominant constraint: C5_DA_SOC_dyn_22 (contribution 8.9%)

  P_PV_DA:
    Maximum change: 32.00, mean change: 6.59
    Dominant constraint: C5_DA_SOC_dyn_22 (contribution 8.1%)

  P_PV2B_DA:
    Maximum change: 27.00, mean change: 2.41
    Dominant constraint: C8_DA_POI_export (contribution 66.0%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C3_DA_dis_limit (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.29
    Dominant constraint: C1_DA_PV_balance (contribution 44.1%)

  P_dis_RT:
    Maximum change: 45.94, mean change: 9.48
    Dominant constraint: C1_RT_PV_balance (contribution 28.5%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 12.49
    Dominant constraint: C5_DA_SOC_dyn_22 (contribution 9.0%)

  SOC_RT:
    Maximum change: 0.28, mean change: 0.09
    Dominant constraint: C5_DA_SOC_dyn_22 (contribution 8.9%)

  P_PV_RT:
    Maximum change: 19.59, mean change: 1.72
    Dominant constraint: C5_DA_SOC_dyn_22 (contribution 8.8%)

  P_PV2B_RT:
    Maximum change: 19.97, mean change: 1.21
    Dominant constraint: C1_DA_PV_balance (contribution 41.5%)

  P_curt_RT:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C3_DA_dis_limit (contribution 0.0%)

  u_RT:
    Maximum change: 1.00, mean change: 0.25
    Dominant constraint: C1_DA_PV_balance (contribution 30.1%)

[Improvement Suggestions]
  Showing top 83 of 83 suggestions

  🔴 [HIGH] C3_DA_dis_limit (sensitivity=0.820)
    Evidence: The actual scenario is additionally binding for 2 intervals (intervals [1, 12, 22]), indicating that forecast error hid the need for this constraint
    Evidence: Maximum dual change is 101.3, mean dual change is 10.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Tighten] Add a safety margin to C3_DA_dis_limit to prevent forecast error from causing the constraint to be overlooked
    -> [Objective improvement] Introduce a robustness penalty related to C3_DA_dis_limit in the objective to reduce sensitivity to forecast error

  🔴 [HIGH] C2_RT_dis_limit (sensitivity=0.777)
    Evidence: The actual scenario is additionally binding for 6 intervals (intervals [2, 8, 13, 18, 21, 23, 39, 41, 43, 45]), indicating that forecast error hid the need for this constraint
    Evidence: Related forecast error: lambda_DA, bias=+49.12, MAE=52.04
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +49.12); introduce an asymmetric margin in C2_RT_dis_limit to leave more buffer for overestimation

  🔴 [HIGH] C8_DA_POI_export (sensitivity=0.760)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [12, 13]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 221.2, mean dual change is 26.0, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+49.12, MAE=52.04
    -> [Relax] Relax the boundary of C8_DA_POI_export moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C8_DA_POI_export in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +49.12); introduce an asymmetric margin in C8_DA_POI_export to leave more buffer for overestimation

  🔴 [HIGH] C4_RT_dis_ramp_up (sensitivity=0.712)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [1, 7, 12, 17, 20, 22, 42]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_DA, bias=+49.12, MAE=52.04
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +49.12); introduce an asymmetric margin in C4_RT_dis_ramp_up to leave more buffer for overestimation

  🔴 [HIGH] C3_RT_ch_limit (sensitivity=0.702)
    Evidence: The forecast scenario is additionally binding for 5 intervals (intervals [2, 5, 6, 10, 11, 16, 18, 21, 23, 41, 43, 45]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=+8.25, MAE=24.08
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +8.25); introduce an asymmetric margin in C3_RT_ch_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C4_DA_ch_limit (sensitivity=0.690)
    Evidence: The forecast scenario is additionally binding for 8 intervals (intervals [0, 1, 6, 7, 8, 10, 11, 12, 22]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_DA, bias=+49.12, MAE=52.04
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +49.12); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.631)
    Evidence: The forecast scenario is additionally binding for 5 intervals (intervals [2, 8, 13, 18, 21, 38, 41]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.609)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [3, 9, 14, 18, 41]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: f_PV_DA, bias=+0.06, MAE=0.06
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error
    -> [Asymmetric constraint] f_PV_DA is systematically overestimated (bias +0.06); introduce an asymmetric margin in C5_RT_ch_ramp_up to leave more buffer for overestimation

  🟡 [MEDIUM] C5_RT_ch_ramp_down (sensitivity=0.585)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [0, 7, 12, 16, 20, 42]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error

  🟢 [LOW] C1_DA_PV_balance (sensitivity=0.400)
    Evidence: Maximum dual change is 145.3, mean dual change is 26.1, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+49.12, MAE=52.04
    -> [Objective improvement] Introduce a robustness penalty related to C1_DA_PV_balance in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +49.12); introduce an asymmetric margin in C1_DA_PV_balance to leave more buffer for overestimation

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 9170.4, mean dual change is 9170.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 9170.4, mean dual change is 9170.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 3855.4, mean dual change is 3855.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 3855.4, mean dual change is 3855.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 3855.4, mean dual change is 3855.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 984.2, mean dual change is 984.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 984.2, mean dual change is 984.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 984.2, mean dual change is 984.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 984.2, mean dual change is 984.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 984.2, mean dual change is 984.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 8105.4, mean dual change is 8105.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 8105.4, mean dual change is 8105.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 3855.4, mean dual change is 3855.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 8105.4, mean dual change is 8105.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 8105.4, mean dual change is 8105.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 18694.9, mean dual change is 18694.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 3855.4, mean dual change is 3855.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 3855.4, mean dual change is 3855.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 3855.4, mean dual change is 3855.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 3855.4, mean dual change is 3855.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 3855.4, mean dual change is 3855.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 3855.4, mean dual change is 3855.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 3855.4, mean dual change is 3855.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 2277.6, mean dual change is 2277.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 2277.6, mean dual change is 2277.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 2277.6, mean dual change is 2277.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 2277.6, mean dual change is 2277.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 2277.6, mean dual change is 2277.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 2277.6, mean dual change is 2277.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 2277.6, mean dual change is 2277.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 2277.6, mean dual change is 2277.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 2277.6, mean dual change is 2277.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 2277.6, mean dual change is 2277.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 2277.6, mean dual change is 2277.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 2277.6, mean dual change is 2277.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 2277.6, mean dual change is 2277.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 2277.6, mean dual change is 2277.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 3476.0, mean dual change is 3476.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 544.1, mean dual change is 544.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 544.1, mean dual change is 544.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 544.1, mean dual change is 544.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 544.1, mean dual change is 544.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 544.1, mean dual change is 544.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 544.1, mean dual change is 544.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 544.1, mean dual change is 544.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 2277.6, mean dual change is 2277.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 544.1, mean dual change is 544.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 544.1, mean dual change is 544.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 544.1, mean dual change is 544.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 544.1, mean dual change is 544.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 544.1, mean dual change is 544.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 544.1, mean dual change is 544.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 544.1, mean dual change is 544.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 544.1, mean dual change is 544.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 544.1, mean dual change is 544.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 544.1, mean dual change is 544.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 2277.6, mean dual change is 2277.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 544.1, mean dual change is 544.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 544.1, mean dual change is 544.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 544.1, mean dual change is 544.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 544.1, mean dual change is 544.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 544.1, mean dual change is 544.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 544.1, mean dual change is 544.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 12970.1, mean dual change is 12970.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_47 (sensitivity=0.400)
    Evidence: Maximum dual change is 12970.1, mean dual change is 12970.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_47 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 2277.6, mean dual change is 2277.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 2277.6, mean dual change is 2277.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 2277.6, mean dual change is 2277.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 2277.6, mean dual change is 2277.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 2277.6, mean dual change is 2277.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C9_RT_POI_export (sensitivity=0.394)
    Evidence: Related forecast error: f_PV_RT, bias=+0.01, MAE=0.01
    -> [Asymmetric constraint] f_PV_RT is systematically overestimated (bias +0.01); introduce an asymmetric margin in C9_RT_POI_export to leave more buffer for overestimation

  🟢 [LOW] C10_RT_POI_import (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [7, 8, 9, 12, 13, 14]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C10_RT_POI_import to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C9_DA_POI_import (sensitivity=0.300)

[Overall Diagnosis]
  Highly sensitive constraints: ['C3_DA_dis_limit', 'C2_RT_dis_limit', 'C8_DA_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+49.12) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250624 (|objective_diff|=89,601.86)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 313,790.73
  Actual scenario: 224,188.87
  Difference: -89,601.86 (-28.6%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C4_RT_dis_ramp_up
      Sensitivity score: 0.940 | Priority: HIGH
      Dual change: max=212.71, mean=5.90
      Active-set change: +4 intervals
      Additional binding intervals in predicted scenario: [8, 10, 14, 18, 21]
      Additional binding intervals in actual scenario: [23]
      Diagnosis: Maximum dual change is 212.7, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 4 more intervals than the actual scenario; Additional binding intervals: [8, 10, 14, 18, 21]

  [2] C9_RT_POI_export
      Sensitivity score: 0.820 | Priority: HIGH
      Dual change: max=200.00, mean=7.62
      Active-set change: -2 intervals
      Additional binding intervals in actual scenario: [24, 42]
      Diagnosis: Maximum dual change is 200.0, indicating that forecast error materially changed the marginal value of this constraint; The actual scenario is binding for 2 more intervals than the forecast scenario

  [3] C3_DA_dis_limit
      Sensitivity score: 0.808 | Priority: HIGH
      Dual change: max=97.08, mean=8.25
      Active-set change: +2 intervals
      Additional binding intervals in predicted scenario: [10, 13, 21]
      Additional binding intervals in actual scenario: [2]
      Diagnosis: Maximum dual change is 97.1, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 2 more intervals than the actual scenario; Additional binding intervals: [10, 13, 21]

  [4] C8_DA_POI_export
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=197.61, mean=37.95
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [21]
      Diagnosis: Maximum dual change is 197.6, indicating that forecast error materially changed the marginal value of this constraint; The actual scenario is binding for 1 more intervals than the forecast scenario

  [5] C2_RT_dis_limit
      Sensitivity score: 0.700 | Priority: MEDIUM
      Dual change: max=203.82, mean=5.16
      Active-set change: +0 intervals
      Additional binding intervals in predicted scenario: [23, 24, 28, 38, 41]
      Additional binding intervals in actual scenario: [9, 11, 15, 19, 22]
      Diagnosis: Maximum dual change is 203.8, indicating that forecast error materially changed the marginal value of this constraint

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 10.83
    Dominant constraint: C8_DA_POI_export (contribution 47.5%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 5.56
    Dominant constraint: C1_DA_PV_balance (contribution 41.6%)

  SOC_DA:
    Maximum change: 0.59, mean change: 0.20
    Dominant constraint: C8_DA_POI_export (contribution 36.5%)

  P_PV_DA:
    Maximum change: 27.00, mean change: 5.00
    Dominant constraint: C8_DA_POI_export (contribution 57.2%)

  P_PV2B_DA:
    Maximum change: 32.00, mean change: 5.01
    Dominant constraint: C8_DA_POI_export (contribution 56.3%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_RT_dis_ramp_up (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.21
    Dominant constraint: C1_DA_PV_balance (contribution 43.6%)

  P_dis_RT:
    Maximum change: 41.59, mean change: 4.98
    Dominant constraint: C8_DA_POI_export (contribution 27.9%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 9.63
    Dominant constraint: C8_DA_POI_export (contribution 43.4%)

  SOC_RT:
    Maximum change: 0.71, mean change: 0.25
    Dominant constraint: C8_DA_POI_export (contribution 47.1%)

  P_PV_RT:
    Maximum change: 46.31, mean change: 5.43
    Dominant constraint: C4_RT_dis_ramp_up (contribution 32.9%)

  P_PV2B_RT:
    Maximum change: 50.00, mean change: 5.17
    Dominant constraint: C4_RT_dis_ramp_up (contribution 41.6%)

  P_curt_RT:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_RT_dis_ramp_up (contribution 0.0%)

  u_RT:
    Maximum change: 1.00, mean change: 0.21
    Dominant constraint: C8_DA_POI_export (contribution 22.0%)

[Improvement Suggestions]
  Showing top 86 of 86 suggestions

  🔴 [HIGH] C4_RT_dis_ramp_up (sensitivity=0.940)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [8, 10, 14, 18, 21]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 212.7, mean dual change is 5.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C4_RT_dis_ramp_up in the objective to reduce sensitivity to forecast error

  🔴 [HIGH] C9_RT_POI_export (sensitivity=0.820)
    Evidence: The actual scenario is additionally binding for 2 intervals (intervals [24, 42]), indicating that forecast error hid the need for this constraint
    Evidence: Maximum dual change is 200.0, mean dual change is 7.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Tighten] Add a safety margin to C9_RT_POI_export to prevent forecast error from causing the constraint to be overlooked
    -> [Objective improvement] Introduce a robustness penalty related to C9_RT_POI_export in the objective to reduce sensitivity to forecast error

  🔴 [HIGH] C3_DA_dis_limit (sensitivity=0.808)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [10, 13, 21]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 97.1, mean dual change is 8.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of C3_DA_dis_limit moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C3_DA_dis_limit in the objective to reduce sensitivity to forecast error

  🔴 [HIGH] C8_DA_POI_export (sensitivity=0.760)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [21]), indicating that forecast error hid the need for this constraint
    Evidence: Maximum dual change is 197.6, mean dual change is 38.0, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+35.02, MAE=48.31
    -> [Tighten] Add a safety margin to C8_DA_POI_export to prevent forecast error from causing the constraint to be overlooked
    -> [Objective improvement] Introduce a robustness penalty related to C8_DA_POI_export in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +35.02); introduce an asymmetric margin in C8_DA_POI_export to leave more buffer for overestimation

  🟡 [MEDIUM] C2_RT_dis_limit (sensitivity=0.700)
    Evidence: Maximum dual change is 203.8, mean dual change is 5.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C2_RT_dis_limit in the objective to reduce sensitivity to forecast error

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.600)
    Evidence: The forecast scenario is additionally binding for 5 intervals (intervals [9, 11, 15, 19, 22]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C4_DA_ch_limit (sensitivity=0.547)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [1, 2, 9, 23]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_down (sensitivity=0.498)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [6, 12, 14, 18]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.481)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [4, 13, 15]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C10_RT_POI_import (sensitivity=0.480)
    Evidence: The actual scenario is additionally binding for 3 intervals (intervals [7, 8, 13, 14, 16]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C10_RT_POI_import to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C1_RT_PV_balance (sensitivity=0.400)
    Evidence: Maximum dual change is 219.3, mean dual change is 12.9, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+35.02, MAE=48.31
    -> [Objective improvement] Introduce a robustness penalty related to C1_RT_PV_balance in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +35.02); introduce an asymmetric margin in C1_RT_PV_balance to leave more buffer for overestimation

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 3332.5, mean dual change is 3332.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 3332.5, mean dual change is 3332.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 1442.0, mean dual change is 1442.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 1442.0, mean dual change is 1442.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 1442.0, mean dual change is 1442.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 5512.5, mean dual change is 5512.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 5512.5, mean dual change is 5512.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 5512.5, mean dual change is 5512.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 5512.5, mean dual change is 5512.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 5512.5, mean dual change is 5512.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 5512.5, mean dual change is 5512.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 5512.5, mean dual change is 5512.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 3332.5, mean dual change is 3332.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 5512.5, mean dual change is 5512.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 5512.5, mean dual change is 5512.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 5512.5, mean dual change is 5512.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 8274.4, mean dual change is 8274.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 3332.5, mean dual change is 3332.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 3332.5, mean dual change is 3332.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 3332.5, mean dual change is 3332.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 3332.5, mean dual change is 3332.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 3332.5, mean dual change is 3332.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 3332.5, mean dual change is 3332.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 3332.5, mean dual change is 3332.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_47 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_47 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 2430.7, mean dual change is 2430.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C3_RT_ch_limit (sensitivity=0.358)

  🟢 [LOW] C1_DA_PV_balance (sensitivity=0.311)
    Evidence: Maximum dual change is 77.9, mean dual change is 28.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C1_DA_PV_balance in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C9_DA_POI_import (sensitivity=0.300)

[Overall Diagnosis]
  Highly sensitive constraints: ['C4_RT_dis_ramp_up', 'C9_RT_POI_export', 'C3_DA_dis_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+35.02) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250627 (|objective_diff|=76,191.03)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 88,880.52
  Actual scenario: 12,689.49
  Difference: -76,191.03 (-85.7%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C4_DA_ch_limit
      Sensitivity score: 0.788 | Priority: HIGH
      Dual change: max=47.02, mean=9.33
      Active-set change: +10 intervals
      Additional binding intervals in predicted scenario: [1, 6, 8, 9, 10, 11, 12, 13, 14, 20, 21]
      Additional binding intervals in actual scenario: [16]
      Diagnosis: The forecast scenario is binding for 10 more intervals than the actual scenario; Additional binding intervals: [1, 6, 8, 9, 10, 11, 12, 13, 14, 20, 21]

  [2] C3_DA_dis_limit
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=116.73, mean=13.26
      Active-set change: -1 intervals
      Additional binding intervals in predicted scenario: [18]
      Additional binding intervals in actual scenario: [8, 14]
      Diagnosis: Maximum dual change is 116.7, indicating that forecast error materially changed the marginal value of this constraint; The actual scenario is binding for 1 more intervals than the forecast scenario

  [3] C3_RT_ch_limit
      Sensitivity score: 0.744 | Priority: HIGH
      Dual change: max=36.08, mean=2.98
      Active-set change: +18 intervals
      Additional binding intervals in predicted scenario: [4, 6, 10, 11, 12, 17, 21, 22, 23, 24, 25, 30, 32, 33, 37, 38, 44, 46, 47]
      Additional binding intervals in actual scenario: [16]
      Diagnosis: The forecast scenario is binding for 18 more intervals than the actual scenario; Additional binding intervals: [4, 6, 10, 11, 12, 17, 21, 22, 23, 24, 25, 30, 32, 33, 37, 38, 44, 46, 47]

  [4] C4_RT_dis_ramp_up
      Sensitivity score: 0.740 | Priority: HIGH
      Dual change: max=34.97, mean=1.99
      Active-set change: +5 intervals
      Additional binding intervals in predicted scenario: [5, 7, 20, 22, 26, 31, 40, 43, 46]
      Additional binding intervals in actual scenario: [25, 27, 30, 39]
      Diagnosis: The forecast scenario is binding for 5 more intervals than the actual scenario; Additional binding intervals: [5, 7, 20, 22, 26, 31, 40, 43, 46]

  [5] C5_RT_ch_ramp_up
      Sensitivity score: 0.682 | Priority: MEDIUM
      Dual change: max=20.41, mean=1.00
      Active-set change: +8 intervals
      Additional binding intervals in predicted scenario: [0, 4, 9, 13, 16, 19, 25, 30, 32, 42, 44]
      Additional binding intervals in actual scenario: [3, 12, 18]
      Diagnosis: The forecast scenario is binding for 8 more intervals than the actual scenario; Additional binding intervals: [0, 4, 9, 13, 16, 19, 25, 30, 32, 42, 44]

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 13.33
    Dominant constraint: C1_DA_PV_balance (contribution 69.2%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 14.95
    Dominant constraint: C4_DA_ch_limit (contribution 31.4%)

  SOC_DA:
    Maximum change: 0.46, mean change: 0.14
    Dominant constraint: C1_DA_PV_balance (contribution 52.5%)

  P_PV_DA:
    Maximum change: 21.21, mean change: 5.29
    Dominant constraint: C5_DA_SOC_dyn_20 (contribution 5.6%)

  P_PV2B_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.29
    Dominant constraint: C1_DA_PV_balance (contribution 71.9%)

  P_dis_RT:
    Maximum change: 50.00, mean change: 13.54
    Dominant constraint: C1_RT_PV_balance (contribution 35.4%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 13.95
    Dominant constraint: C1_DA_PV_balance (contribution 46.7%)

  SOC_RT:
    Maximum change: 0.49, mean change: 0.18
    Dominant constraint: C1_DA_PV_balance (contribution 34.0%)

  P_PV_RT:
    Maximum change: 23.47, mean change: 3.09
    Dominant constraint: C5_DA_SOC_dyn_20 (contribution 5.9%)

  P_PV2B_RT:
    Maximum change: 22.48, mean change: 2.71
    Dominant constraint: C1_RT_PV_balance (contribution 26.1%)

  P_curt_RT:
    Maximum change: 4.69, mean change: 0.17
    Dominant constraint: C1_RT_PV_balance (contribution 31.1%)

  u_RT:
    Maximum change: 1.00, mean change: 0.40
    Dominant constraint: C1_RT_PV_balance (contribution 31.6%)

[Improvement Suggestions]
  Showing top 83 of 83 suggestions

  🔴 [HIGH] C4_DA_ch_limit (sensitivity=0.788)
    Evidence: The forecast scenario is additionally binding for 10 intervals (intervals [1, 6, 8, 9, 10, 11, 12, 13, 14, 20, 21]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_DA, bias=+45.12, MAE=47.81
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +45.12); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for overestimation

  🔴 [HIGH] C3_DA_dis_limit (sensitivity=0.760)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [8, 14]), indicating that forecast error hid the need for this constraint
    Evidence: Maximum dual change is 116.7, mean dual change is 13.3, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+45.12, MAE=47.81
    -> [Tighten] Add a safety margin to C3_DA_dis_limit to prevent forecast error from causing the constraint to be overlooked
    -> [Objective improvement] Introduce a robustness penalty related to C3_DA_dis_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +45.12); introduce an asymmetric margin in C3_DA_dis_limit to leave more buffer for overestimation

  🔴 [HIGH] C3_RT_ch_limit (sensitivity=0.744)
    Evidence: The forecast scenario is additionally binding for 18 intervals (intervals [4, 6, 10, 11, 12, 17, 21, 22, 23, 24, 25, 30, 32, 33, 37, 38, 44, 46, 47]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=+6.81, MAE=24.51
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +6.81); introduce an asymmetric margin in C3_RT_ch_limit to leave more buffer for overestimation

  🔴 [HIGH] C4_RT_dis_ramp_up (sensitivity=0.740)
    Evidence: The forecast scenario is additionally binding for 5 intervals (intervals [5, 7, 20, 22, 26, 31, 40, 43, 46]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.682)
    Evidence: The forecast scenario is additionally binding for 8 intervals (intervals [0, 4, 9, 13, 16, 19, 25, 30, 32, 42, 44]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.675)
    Evidence: The forecast scenario is additionally binding for 5 intervals (intervals [6, 8, 25, 30, 32, 37, 42, 44]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C2_RT_dis_limit (sensitivity=0.668)
    Evidence: The actual scenario is additionally binding for 9 intervals (intervals [4, 6, 8, 21, 22, 25, 30, 32, 37, 38, 41, 44, 46, 47]), indicating that forecast error hid the need for this constraint
    Evidence: Related forecast error: f_PV_DA, bias=+0.03, MAE=0.04
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked
    -> [Asymmetric constraint] f_PV_DA is systematically overestimated (bias +0.03); introduce an asymmetric margin in C2_RT_dis_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C5_RT_ch_ramp_down (sensitivity=0.639)
    Evidence: The forecast scenario is additionally binding for 9 intervals (intervals [1, 7, 12, 15, 18, 20, 26, 31, 33, 40, 43, 45]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C10_RT_POI_import (sensitivity=0.420)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [10, 11, 12, 17]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C10_RT_POI_import moderately to leave buffer against forecast error

  🟢 [LOW] C1_DA_PV_balance (sensitivity=0.400)
    Evidence: Maximum dual change is 180.7, mean dual change is 47.8, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+45.12, MAE=47.81
    -> [Objective improvement] Introduce a robustness penalty related to C1_DA_PV_balance in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +45.12); introduce an asymmetric margin in C1_DA_PV_balance to leave more buffer for overestimation

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 4729.0, mean dual change is 4729.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 4729.0, mean dual change is 4729.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 9421.8, mean dual change is 9421.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 9421.8, mean dual change is 9421.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 12652.0, mean dual change is 12652.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 12652.0, mean dual change is 12652.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 12652.0, mean dual change is 12652.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 12652.0, mean dual change is 12652.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 11800.5, mean dual change is 11800.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 11800.5, mean dual change is 11800.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 11800.5, mean dual change is 11800.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 11800.5, mean dual change is 11800.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 4729.0, mean dual change is 4729.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 20448.5, mean dual change is 20448.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 20448.5, mean dual change is 20448.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 4729.0, mean dual change is 4729.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 4729.0, mean dual change is 4729.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 4729.0, mean dual change is 4729.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 4729.0, mean dual change is 4729.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 4729.0, mean dual change is 4729.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 9421.8, mean dual change is 9421.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 9421.8, mean dual change is 9421.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 1815.8, mean dual change is 1815.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 1815.8, mean dual change is 1815.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 1815.8, mean dual change is 1815.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 1815.8, mean dual change is 1815.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 1815.8, mean dual change is 1815.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 1815.8, mean dual change is 1815.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 1815.8, mean dual change is 1815.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 1815.8, mean dual change is 1815.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 1815.8, mean dual change is 1815.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 1815.8, mean dual change is 1815.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 1815.8, mean dual change is 1815.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 1815.8, mean dual change is 1815.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 1815.8, mean dual change is 1815.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 1815.8, mean dual change is 1815.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 2909.4, mean dual change is 2909.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 2909.4, mean dual change is 2909.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 2909.4, mean dual change is 2909.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 2909.4, mean dual change is 2909.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 2909.4, mean dual change is 2909.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 2877.5, mean dual change is 2877.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 2877.5, mean dual change is 2877.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 2877.5, mean dual change is 2877.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 2877.5, mean dual change is 2877.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 1815.8, mean dual change is 1815.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 2877.5, mean dual change is 2877.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 2877.5, mean dual change is 2877.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 2877.5, mean dual change is 2877.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 2877.5, mean dual change is 2877.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 2877.5, mean dual change is 2877.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 2877.5, mean dual change is 2877.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 2877.5, mean dual change is 2877.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 2877.5, mean dual change is 2877.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 2877.5, mean dual change is 2877.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 2297.2, mean dual change is 2297.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 1815.8, mean dual change is 1815.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 2297.2, mean dual change is 2297.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 2297.2, mean dual change is 2297.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 2297.2, mean dual change is 2297.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 4549.3, mean dual change is 4549.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 4549.3, mean dual change is 4549.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 4549.3, mean dual change is 4549.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 4549.3, mean dual change is 4549.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_47 (sensitivity=0.400)
    Evidence: Maximum dual change is 4549.3, mean dual change is 4549.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_47 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 1815.8, mean dual change is 1815.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 1815.8, mean dual change is 1815.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 1815.8, mean dual change is 1815.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 1815.8, mean dual change is 1815.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 1815.8, mean dual change is 1815.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C9_DA_POI_import (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [1, 6]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C9_DA_POI_import moderately to leave buffer against forecast error

  🟢 [LOW] C8_DA_POI_export (sensitivity=0.300)

  🟢 [LOW] C9_RT_POI_export (sensitivity=0.300)

[Overall Diagnosis]
  Highly sensitive constraints: ['C4_DA_ch_limit', 'C3_DA_dis_limit', 'C3_RT_ch_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+45.12) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250626 (|objective_diff|=74,708.01)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 127,539.76
  Actual scenario: 52,831.76
  Difference: -74,708.01 (-58.6%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C3_DA_dis_limit
      Sensitivity score: 0.820 | Priority: HIGH
      Dual change: max=104.65, mean=11.83
      Active-set change: +2 intervals
      Additional binding intervals in predicted scenario: [12, 13, 14, 18, 19]
      Additional binding intervals in actual scenario: [1, 9, 21]
      Diagnosis: Maximum dual change is 104.6, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 2 more intervals than the actual scenario; Additional binding intervals: [12, 13, 14, 18, 19]

  [2] C4_DA_ch_limit
      Sensitivity score: 0.749 | Priority: HIGH
      Dual change: max=37.28, mean=6.53
      Active-set change: +10 intervals
      Additional binding intervals in predicted scenario: [0, 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 21, 22, 23]
      Additional binding intervals in actual scenario: [12, 13, 14, 18]
      Diagnosis: The forecast scenario is binding for 10 more intervals than the actual scenario; Additional binding intervals: [0, 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 21, 22, 23]

  [3] C8_DA_POI_export
      Sensitivity score: 0.700 | Priority: MEDIUM
      Dual change: max=178.66, mean=31.29
      Active-set change: +0 intervals
      Additional binding intervals in predicted scenario: [20, 21]
      Additional binding intervals in actual scenario: [18, 19]
      Diagnosis: Maximum dual change is 178.7, indicating that forecast error materially changed the marginal value of this constraint

  [4] C9_RT_POI_export
      Sensitivity score: 0.680 | Priority: MEDIUM
      Dual change: max=34.88, mean=3.19
      Active-set change: -4 intervals
      Additional binding intervals in predicted scenario: [25, 38, 41]
      Additional binding intervals in actual scenario: [31, 32, 33, 34, 36, 37, 39]
      Diagnosis: The actual scenario is binding for 4 more intervals than the forecast scenario

  [5] C2_RT_dis_limit
      Sensitivity score: 0.670 | Priority: MEDIUM
      Dual change: max=17.43, mean=4.02
      Active-set change: -9 intervals
      Additional binding intervals in predicted scenario: [24, 36, 37, 39]
      Additional binding intervals in actual scenario: [6, 9, 13, 15, 18, 19, 22, 25, 29, 40, 41, 44, 46]
      Diagnosis: The actual scenario is binding for 9 more intervals than the forecast scenario

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 19.77
    Dominant constraint: C1_DA_PV_balance (contribution 41.7%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 12.23
    Dominant constraint: C6_RT_SOC_dyn_40 (contribution 2.4%)

  SOC_DA:
    Maximum change: 0.87, mean change: 0.27
    Dominant constraint: C6_RT_SOC_dyn_40 (contribution 2.3%)

  P_PV_DA:
    Maximum change: 42.91, mean change: 7.21
    Dominant constraint: C8_DA_POI_export (contribution 4.2%)

  P_PV2B_DA:
    Maximum change: 50.00, mean change: 5.16
    Dominant constraint: C1_DA_PV_balance (contribution 44.0%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C3_DA_dis_limit (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.58
    Dominant constraint: C1_DA_PV_balance (contribution 37.1%)

  P_dis_RT:
    Maximum change: 50.00, mean change: 11.84
    Dominant constraint: C8_DA_POI_export (contribution 27.2%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 7.44
    Dominant constraint: C1_DA_PV_balance (contribution 40.3%)

  SOC_RT:
    Maximum change: 0.68, mean change: 0.16
    Dominant constraint: C1_DA_PV_balance (contribution 21.4%)

  P_PV_RT:
    Maximum change: 45.02, mean change: 4.22
    Dominant constraint: C6_RT_SOC_dyn_40 (contribution 2.3%)

  P_PV2B_RT:
    Maximum change: 50.00, mean change: 3.62
    Dominant constraint: C8_DA_POI_export (contribution 39.1%)

  P_curt_RT:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C3_DA_dis_limit (contribution 0.0%)

  u_RT:
    Maximum change: 1.00, mean change: 0.44
    Dominant constraint: C1_DA_PV_balance (contribution 27.8%)

[Improvement Suggestions]
  Showing top 84 of 84 suggestions

  🔴 [HIGH] C3_DA_dis_limit (sensitivity=0.820)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [12, 13, 14, 18, 19]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 104.6, mean dual change is 11.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of C3_DA_dis_limit moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C3_DA_dis_limit in the objective to reduce sensitivity to forecast error

  🔴 [HIGH] C4_DA_ch_limit (sensitivity=0.749)
    Evidence: The forecast scenario is additionally binding for 10 intervals (intervals [0, 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 21, 22, 23]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: f_PV_DA, bias=+0.06, MAE=0.06
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] f_PV_DA is systematically overestimated (bias +0.06); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C8_DA_POI_export (sensitivity=0.700)
    Evidence: Maximum dual change is 178.7, mean dual change is 31.3, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+27.37, MAE=44.23
    -> [Objective improvement] Introduce a robustness penalty related to C8_DA_POI_export in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +27.37); introduce an asymmetric margin in C8_DA_POI_export to leave more buffer for overestimation

  🟡 [MEDIUM] C9_RT_POI_export (sensitivity=0.680)
    Evidence: The actual scenario is additionally binding for 4 intervals (intervals [31, 32, 33, 34, 36, 37, 39]), indicating that forecast error hid the need for this constraint
    Evidence: Related forecast error: lambda_RT, bias=+12.24, MAE=21.77
    -> [Tighten] Add a safety margin to C9_RT_POI_export to prevent forecast error from causing the constraint to be overlooked
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +12.24); introduce an asymmetric margin in C9_RT_POI_export to leave more buffer for overestimation

  🟡 [MEDIUM] C2_RT_dis_limit (sensitivity=0.670)
    Evidence: The actual scenario is additionally binding for 9 intervals (intervals [6, 9, 13, 15, 18, 19, 22, 25, 29, 40, 41, 44, 46]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked

  🟡 [MEDIUM] C3_RT_ch_limit (sensitivity=0.666)
    Evidence: The forecast scenario is additionally binding for 20 intervals (intervals [6, 9, 11, 13, 14, 15, 18, 19, 21, 22, 25, 29, 31, 32, 33, 34, 40, 41, 42, 43, 44, 45, 46]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_DA, bias=+27.37, MAE=44.23
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +27.37); introduce an asymmetric margin in C3_RT_ch_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.627)
    Evidence: The forecast scenario is additionally binding for 5 intervals (intervals [9, 14, 19, 22, 43, 46]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=+12.24, MAE=21.77
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +12.24); introduce an asymmetric margin in C4_RT_dis_ramp_down to leave more buffer for overestimation

  🟡 [MEDIUM] C4_RT_dis_ramp_up (sensitivity=0.603)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [8, 13, 21, 40, 44]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C9_DA_POI_import (sensitivity=0.600)
    Evidence: The forecast scenario is additionally binding for 5 intervals (intervals [0, 2, 6, 7, 8]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C9_DA_POI_import moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_down (sensitivity=0.595)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [3, 8, 11, 17, 32]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.576)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [2, 6, 10, 16, 30]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error

  🟢 [LOW] C1_DA_PV_balance (sensitivity=0.400)
    Evidence: Maximum dual change is 131.0, mean dual change is 34.3, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: f_PV_DA, bias=+0.06, MAE=0.06
    -> [Objective improvement] Introduce a robustness penalty related to C1_DA_PV_balance in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] f_PV_DA is systematically overestimated (bias +0.06); introduce an asymmetric margin in C1_DA_PV_balance to leave more buffer for overestimation

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 4613.5, mean dual change is 4613.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 4613.5, mean dual change is 4613.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 4331.9, mean dual change is 4331.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 4331.9, mean dual change is 4331.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 8481.9, mean dual change is 8481.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 8481.9, mean dual change is 8481.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 8481.9, mean dual change is 8481.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 8286.4, mean dual change is 8286.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 8286.4, mean dual change is 8286.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 8286.4, mean dual change is 8286.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 8286.4, mean dual change is 8286.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 8286.4, mean dual change is 8286.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 4613.5, mean dual change is 4613.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 8286.4, mean dual change is 8286.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 1313.0, mean dual change is 1313.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 1313.0, mean dual change is 1313.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 1313.0, mean dual change is 1313.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 4613.5, mean dual change is 4613.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 4613.5, mean dual change is 4613.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 4613.5, mean dual change is 4613.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 4331.9, mean dual change is 4331.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 4331.9, mean dual change is 4331.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 4331.9, mean dual change is 4331.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 4331.9, mean dual change is 4331.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 7767.4, mean dual change is 7767.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 7767.4, mean dual change is 7767.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 6357.0, mean dual change is 6357.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 6357.0, mean dual change is 6357.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 6357.0, mean dual change is 6357.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 6357.0, mean dual change is 6357.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 6357.0, mean dual change is 6357.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 6357.0, mean dual change is 6357.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 6357.0, mean dual change is 6357.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 6357.0, mean dual change is 6357.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 6357.0, mean dual change is 6357.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 6357.0, mean dual change is 6357.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 7767.4, mean dual change is 7767.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 2375.6, mean dual change is 2375.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 2375.6, mean dual change is 2375.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 2375.6, mean dual change is 2375.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 2375.6, mean dual change is 2375.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 2375.6, mean dual change is 2375.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 2375.6, mean dual change is 2375.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 2375.6, mean dual change is 2375.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 2375.6, mean dual change is 2375.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 2375.6, mean dual change is 2375.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 4814.6, mean dual change is 4814.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 7767.4, mean dual change is 7767.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 866.2, mean dual change is 866.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 866.2, mean dual change is 866.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 866.2, mean dual change is 866.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 866.2, mean dual change is 866.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 866.2, mean dual change is 866.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 866.2, mean dual change is 866.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 866.2, mean dual change is 866.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 866.2, mean dual change is 866.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 866.2, mean dual change is 866.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 866.2, mean dual change is 866.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 7767.4, mean dual change is 7767.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 8614.3, mean dual change is 8614.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 8614.3, mean dual change is 8614.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 8614.3, mean dual change is 8614.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 8614.3, mean dual change is 8614.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 8614.3, mean dual change is 8614.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 8614.3, mean dual change is 8614.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 8614.3, mean dual change is 8614.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 7767.4, mean dual change is 7767.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 7767.4, mean dual change is 7767.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 6357.0, mean dual change is 6357.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 6357.0, mean dual change is 6357.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 6357.0, mean dual change is 6357.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C10_RT_POI_import (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [11]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C10_RT_POI_import moderately to leave buffer against forecast error

[Overall Diagnosis]
  Highly sensitive constraints: ['C3_DA_dis_limit', 'C4_DA_ch_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+27.37) and is the main trigger of constraint sensitivity

[Top 150 Constraint Attribution Report Across Remaining Periods]
  Aggregated from 10 remaining periods; showing top 87 of 87 constraints by average sensitivity.

  [1] C4_DA_ch_limit
    Average sensitivity: 0.741 | Max sensitivity: 0.989 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=47.229, dual_mean=7.802, binding=7.800, slack_max_ratio=50000000.000, slack_mean_ratio=18707525.974
    Priority counts: HIGH=7, MEDIUM=3, LOW=0
    Representative diagnosis: The forecast scenario is binding for 4 more intervals than the actual scenario; Additional binding intervals: [0, 1, 7, 8, 10, 23]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately; High-priority improvement item
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [2] C3_DA_dis_limit
    Average sensitivity: 0.700 | Max sensitivity: 0.940 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=81.577, dual_mean=11.234, binding=2.000, slack_max_ratio=30122282.808, slack_mean_ratio=2528547.165
    Priority counts: HIGH=4, MEDIUM=6, LOW=0
    Representative diagnosis: Maximum dual change is 55.9, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [14, 19, 22]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [3] C8_DA_POI_export
    Average sensitivity: 0.682 | Max sensitivity: 0.880 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=108.998, dual_mean=13.828, binding=1.200, slack_max_ratio=20366368.120, slack_mean_ratio=1226391.729
    Priority counts: HIGH=5, MEDIUM=4, LOW=1
    Representative diagnosis: Maximum dual change is 128.4, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin; High-priority improvement item
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [4] C2_RT_dis_limit
    Average sensitivity: 0.650 | Max sensitivity: 0.733 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=21.419, dual_mean=2.901, binding=8.500, slack_max_ratio=31029564.661, slack_mean_ratio=1381945.759
    Priority counts: HIGH=2, MEDIUM=8, LOW=0
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [5] C5_RT_ch_ramp_up
    Average sensitivity: 0.633 | Max sensitivity: 0.724 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=17.133, dual_mean=0.872, binding=6.200, slack_max_ratio=41629261.765, slack_mean_ratio=4476326.158
    Priority counts: HIGH=2, MEDIUM=8, LOW=0
    Representative diagnosis: The forecast scenario is binding for 2 more intervals than the actual scenario; Additional binding intervals: [8, 19]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [6] C5_RT_ch_ramp_down
    Average sensitivity: 0.629 | Max sensitivity: 0.667 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=13.164, dual_mean=0.621, binding=6.500, slack_max_ratio=40499830.983, slack_mean_ratio=4697413.168
    Priority counts: HIGH=0, MEDIUM=10, LOW=0
    Representative diagnosis: The forecast scenario is binding for 4 more intervals than the actual scenario; Additional binding intervals: [0, 7, 10, 12, 22]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [7] C3_RT_ch_limit
    Average sensitivity: 0.628 | Max sensitivity: 0.688 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=16.040, dual_mean=1.391, binding=12.600, slack_max_ratio=50000000.000, slack_mean_ratio=15904058.384
    Priority counts: HIGH=0, MEDIUM=9, LOW=1
    Representative diagnosis: The forecast scenario is binding for 4 more intervals than the actual scenario; Additional binding intervals: [0, 4, 13, 14, 15, 16, 17, 19, 21]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [8] C4_RT_dis_ramp_up
    Average sensitivity: 0.622 | Max sensitivity: 0.700 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=17.387, dual_mean=1.291, binding=5.600, slack_max_ratio=42406535.193, slack_mean_ratio=4645145.898
    Priority counts: HIGH=1, MEDIUM=9, LOW=0
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [12, 18]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [9] C4_RT_dis_ramp_down
    Average sensitivity: 0.580 | Max sensitivity: 0.643 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=8.460, dual_mean=0.367, binding=5.000, slack_max_ratio=42461380.000, slack_mean_ratio=4066216.471
    Priority counts: HIGH=0, MEDIUM=10, LOW=0
    Representative diagnosis: The forecast scenario is binding for 2 more intervals than the actual scenario; Additional binding intervals: [15, 19]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [10] C9_RT_POI_export
    Average sensitivity: 0.460 | Max sensitivity: 0.694 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=20.584, dual_mean=2.109, binding=1.300, slack_max_ratio=14518357.041, slack_mean_ratio=509026.916
    Priority counts: HIGH=0, MEDIUM=7, LOW=3
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [11] C5_DA_SOC_dyn_0
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=8155.115, dual_mean=8155.115, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 5634.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [12] C5_DA_SOC_dyn_1
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=8155.115, dual_mean=8155.115, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 5634.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [13] C5_DA_SOC_dyn_10
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=7398.869, dual_mean=7398.869, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 3676.7, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [14] C5_DA_SOC_dyn_11
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=7217.164, dual_mean=7217.164, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 288.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [15] C5_DA_SOC_dyn_12
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=7323.764, dual_mean=7323.764, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 288.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [16] C5_DA_SOC_dyn_13
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=7690.626, dual_mean=7690.626, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 288.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [17] C5_DA_SOC_dyn_14
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=7201.532, dual_mean=7201.532, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 288.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [18] C5_DA_SOC_dyn_15
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=7686.418, dual_mean=7686.418, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 288.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [19] C5_DA_SOC_dyn_16
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=7686.418, dual_mean=7686.418, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 288.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [20] C5_DA_SOC_dyn_17
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=7786.891, dual_mean=7786.891, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 288.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [21] C5_DA_SOC_dyn_18
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=7910.150, dual_mean=7910.150, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 288.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [22] C5_DA_SOC_dyn_19
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=7910.150, dual_mean=7910.150, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 288.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [23] C5_DA_SOC_dyn_2
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=8701.362, dual_mean=8701.362, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 2668.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [24] C5_DA_SOC_dyn_20
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=6954.902, dual_mean=6954.902, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 288.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [25] C5_DA_SOC_dyn_3
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=8701.362, dual_mean=8701.362, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 2668.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [26] C5_DA_SOC_dyn_4
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=8517.516, dual_mean=8517.516, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 2668.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [27] C5_DA_SOC_dyn_5
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=8517.516, dual_mean=8517.516, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 2668.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [28] C5_DA_SOC_dyn_6
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=8517.516, dual_mean=8517.516, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 2668.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [29] C5_DA_SOC_dyn_7
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=8263.287, dual_mean=8263.287, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 2668.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [30] C5_DA_SOC_dyn_8
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=8026.916, dual_mean=8026.916, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 2668.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [31] C5_DA_SOC_dyn_9
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=7333.145, dual_mean=7333.145, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 2668.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [32] C6_RT_SOC_dyn_0
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3146.276, dual_mean=3146.276, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1547.9, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [33] C6_RT_SOC_dyn_1
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3146.276, dual_mean=3146.276, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1547.9, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [34] C6_RT_SOC_dyn_10
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3603.153, dual_mean=3603.153, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1547.9, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [35] C6_RT_SOC_dyn_11
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3603.153, dual_mean=3603.153, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1547.9, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [36] C6_RT_SOC_dyn_12
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3721.108, dual_mean=3721.108, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1547.9, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [37] C6_RT_SOC_dyn_13
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3924.612, dual_mean=3924.612, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 3583.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [38] C6_RT_SOC_dyn_14
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3360.114, dual_mean=3360.114, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 3583.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [39] C6_RT_SOC_dyn_15
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3521.608, dual_mean=3521.608, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 3583.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [40] C6_RT_SOC_dyn_16
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3554.473, dual_mean=3554.473, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 3583.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [41] C6_RT_SOC_dyn_17
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3443.563, dual_mean=3443.563, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 3583.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [42] C6_RT_SOC_dyn_18
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3435.537, dual_mean=3435.537, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 3583.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [43] C6_RT_SOC_dyn_19
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3435.537, dual_mean=3435.537, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 3583.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [44] C6_RT_SOC_dyn_2
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3146.276, dual_mean=3146.276, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1547.9, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [45] C6_RT_SOC_dyn_20
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3858.673, dual_mean=3858.673, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 3583.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [46] C6_RT_SOC_dyn_21
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3858.673, dual_mean=3858.673, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 3583.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [47] C6_RT_SOC_dyn_22
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3541.989, dual_mean=3541.989, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 829.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [48] C6_RT_SOC_dyn_23
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3478.676, dual_mean=3478.676, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 829.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [49] C6_RT_SOC_dyn_24
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3512.007, dual_mean=3512.007, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 829.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [50] C6_RT_SOC_dyn_25
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3512.007, dual_mean=3512.007, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 829.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [51] C6_RT_SOC_dyn_26
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3512.007, dual_mean=3512.007, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 829.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [52] C6_RT_SOC_dyn_27
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3512.007, dual_mean=3512.007, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 829.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [53] C6_RT_SOC_dyn_28
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3597.791, dual_mean=3597.791, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 829.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [54] C6_RT_SOC_dyn_29
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3597.791, dual_mean=3597.791, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 829.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [55] C6_RT_SOC_dyn_3
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3165.915, dual_mean=3165.915, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1547.9, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [56] C6_RT_SOC_dyn_30
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3597.791, dual_mean=3597.791, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 829.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [57] C6_RT_SOC_dyn_31
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3796.271, dual_mean=3796.271, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 829.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [58] C6_RT_SOC_dyn_32
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3796.271, dual_mean=3796.271, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 829.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [59] C6_RT_SOC_dyn_33
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3796.271, dual_mean=3796.271, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 829.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [60] C6_RT_SOC_dyn_34
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3946.145, dual_mean=3946.145, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 829.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [61] C6_RT_SOC_dyn_35
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=4184.117, dual_mean=4184.117, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 829.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [62] C6_RT_SOC_dyn_36
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=4184.117, dual_mean=4184.117, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 829.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [63] C6_RT_SOC_dyn_37
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=4633.655, dual_mean=4633.655, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 829.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [64] C6_RT_SOC_dyn_38
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=4633.655, dual_mean=4633.655, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 829.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [65] C6_RT_SOC_dyn_39
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=4753.236, dual_mean=4753.236, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 829.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [66] C6_RT_SOC_dyn_4
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3165.915, dual_mean=3165.915, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1547.9, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [67] C6_RT_SOC_dyn_40
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=4753.236, dual_mean=4753.236, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 829.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [68] C6_RT_SOC_dyn_41
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=4870.939, dual_mean=4870.939, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 829.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [69] C6_RT_SOC_dyn_42
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=4870.939, dual_mean=4870.939, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 829.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [70] C6_RT_SOC_dyn_43
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=4870.939, dual_mean=4870.939, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 829.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [71] C6_RT_SOC_dyn_44
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=4517.702, dual_mean=4517.702, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 829.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [72] C6_RT_SOC_dyn_45
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3928.156, dual_mean=3928.156, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 829.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [73] C6_RT_SOC_dyn_46
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=4356.170, dual_mean=4356.170, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 11508.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [74] C6_RT_SOC_dyn_5
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3603.153, dual_mean=3603.153, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1547.9, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [75] C6_RT_SOC_dyn_6
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3603.153, dual_mean=3603.153, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1547.9, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [76] C6_RT_SOC_dyn_7
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3603.153, dual_mean=3603.153, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1547.9, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [77] C6_RT_SOC_dyn_8
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3603.153, dual_mean=3603.153, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1547.9, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [78] C6_RT_SOC_dyn_9
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3603.153, dual_mean=3603.153, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 1547.9, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [79] C10_RT_POI_import
    Average sensitivity: 0.390 | Max sensitivity: 0.540 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=0.000, dual_mean=0.000, binding=1.500, slack_max_ratio=76108950.000, slack_mean_ratio=3887899.036
    Priority counts: HIGH=0, MEDIUM=4, LOW=6
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [80] C9_DA_POI_import
    Average sensitivity: 0.384 | Max sensitivity: 0.480 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=0.000, dual_mean=0.000, binding=1.400, slack_max_ratio=43480944.993, slack_mean_ratio=4617784.655
    Priority counts: HIGH=0, MEDIUM=5, LOW=5
    Representative diagnosis: Low sensitivity
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [81] C5_DA_SOC_dyn_21
    Average sensitivity: 0.360 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=5585.616, dual_mean=5585.616, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 288.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [82] C5_DA_SOC_dyn_22
    Average sensitivity: 0.360 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=6565.152, dual_mean=6565.152, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Maximum dual change is 288.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [83] C6_RT_SOC_dyn_47
    Average sensitivity: 0.280 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3346.949, dual_mean=3346.949, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [84] C1_DA_PV_balance
    Average sensitivity: 0.263 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=70.531, dual_mean=31.966, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [85] C5_DA_SOC_dyn_23
    Average sensitivity: 0.200 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=3430.634, dual_mean=3430.634, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [86] C2_DA_PV_must_offer
    Average sensitivity: 0.128 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=34.001, dual_mean=6.166, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

  [87] C1_RT_PV_balance
    Average sensitivity: 0.112 | Max sensitivity: 0.171 | Dominant priority: HIGH
    Covered periods: 10 | Average |objective_diff|: 36,527.01
    Average changes: dual_max=27.992, dual_mean=9.902, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=10
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250623', '20250616', '20250622', '20250615', '20250625']

============================================================
