
============================================================
Batch Attribution Analysis Report
============================================================

[Per-Period Objective Summary] (12 periods)
  20250720: objective_diff=-57,453.09, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_DA
  20250721: objective_diff=+8,063.85, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_DA
  20250722: objective_diff=-4,510.90, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_DA
  20250723: objective_diff=-30,010.86, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_DA
  20250724: objective_diff=-23,694.07, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_DA
  20250725: objective_diff=-42,305.24, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_DA
  20250726: objective_diff=-38,278.44, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_DA
  20250727: objective_diff=-63,785.71, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_DA
  20250728: objective_diff=-18,761.95, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_DA
  20250729: objective_diff=+2,839.38, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_DA
  20250730: objective_diff=-31,559.60, top_constraint=C8_DA_POI_export, worst_forecast=lambda_DA
  20250731: objective_diff=-19,158.79, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_DA

[Optimization Model Attribution Across Periods]

============================================================
Batch Attribution Summary
============================================================

[High-Frequency Sensitive Constraints Across Periods] (12 periods)

  C4_DA_ch_limit:
    Frequency: 12/12 (100.0%)
    Average sensitivity: 0.879
    Average dual change: 77.90
    Cumulative active-set change: 86 intervals

  C8_DA_POI_export:
    Frequency: 12/12 (100.0%)
    Average sensitivity: 0.767
    Average dual change: 200.17
    Cumulative active-set change: 16 intervals

  C5_RT_ch_ramp_down:
    Frequency: 12/12 (100.0%)
    Average sensitivity: 0.627
    Average dual change: 18.08
    Cumulative active-set change: 62 intervals

  C2_RT_dis_limit:
    Frequency: 12/12 (100.0%)
    Average sensitivity: 0.648
    Average dual change: 24.50
    Cumulative active-set change: 74 intervals

  C3_RT_ch_limit:
    Frequency: 12/12 (100.0%)
    Average sensitivity: 0.693
    Average dual change: 23.30
    Cumulative active-set change: 129 intervals

[Objective Difference Statistics]
  Mean: -26551.28
  Standard deviation: 22228.92
  Max: +8063.85
  Min: -63785.71

[Batch Forecast Bias Summary]
  lambda_DA: avg_MAE=69.50, avg_RMSE=83.92, avg_MBE=-48.40, normal_ratio=0.58, heavy_tail_ratio=0.75, worst_grade=INVALID
  lambda_RT: avg_MAE=30.30, avg_RMSE=36.85, avg_MBE=-25.57, normal_ratio=0.75, heavy_tail_ratio=1.00, worst_grade=INVALID
  f_PV_DA: avg_MAE=0.04, avg_RMSE=0.07, avg_MBE=+0.03, normal_ratio=0.00, heavy_tail_ratio=1.00, worst_grade=INVALID
  f_PV_RT: avg_MAE=0.01, avg_RMSE=0.01, avg_MBE=-0.00, normal_ratio=0.00, heavy_tail_ratio=1.00, worst_grade=RELIABLE

[Pooled Forecast-vs-Actual Statistical Analysis Across All Periods]

[Forecast Error Statistics]
  f_PV_DA: MAE=0.04, bias=+0.03, MAPE=11.3%
  f_PV_RT: MAE=0.01, bias=-0.00, MAPE=2.4%
  lambda_DA: MAE=69.50, bias=-48.40, MAPE=124.2%
  lambda_RT: MAE=30.30, bias=-25.57, MAPE=65.9%

[Forecast-vs-Actual Bias Statistical Analysis]
  Features analyzed: 4
  Worst feature by RMSE: lambda_DA (RMSE=84.32)
  Non-normal features: ['f_PV_DA', 'f_PV_RT', 'lambda_DA', 'lambda_RT']
  Heavy-tail features: ['f_PV_DA', 'f_PV_RT', 'lambda_DA', 'lambda_RT']
  Unreliable features: ['f_PV_DA', 'lambda_DA', 'lambda_RT']
  Showing top 4 of 4 feature bias reports

  [Feature] lambda_DA
    Accuracy: MAE=69.50, RMSE=84.32, MAPE=124.24%, MBE=-48.40, R2=-1.399
    Distribution: std=69.04, skew=+1.18, kurtosis=+3.62, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-136.06, P50=-54.07, P95=75.51, heavy_tail=True (extreme_ratio=7.64%)
    Temporal: serial_corr=False, trend=改善 (-36.68)
    Conditional: high_vol_mape=0.00%, calm_mape=124.24%, direction_acc=86.46%
    Usability: INVALID | The forecast is invalid and the arbitrage logic cannot be trusted. | Recommended action: Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.

  [Feature] lambda_RT
    Accuracy: MAE=30.30, RMSE=37.03, MAPE=65.87%, MBE=-25.57, R2=0.897
    Distribution: std=26.78, skew=+0.04, kurtosis=+1.24, Shapiro-Wilk检验 p=0.0007, normal=False
    Quantiles: P5=-70.28, P50=-25.69, P95=17.42, heavy_tail=True (extreme_ratio=13.37%)
    Temporal: serial_corr=False, trend=改善 (-15.63)
    Conditional: high_vol_mape=0.00%, calm_mape=65.87%, direction_acc=90.97%
    Usability: INVALID | The forecast is invalid and the arbitrage logic cannot be trusted. | Recommended action: Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.

  [Feature] f_PV_DA
    Accuracy: MAE=0.04, RMSE=0.07, MAPE=19.12%, MBE=+0.03, R2=0.941
    Distribution: std=0.06, skew=+1.06, kurtosis=+1.26, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-0.02, P50=0.00, P95=0.18, heavy_tail=True (extreme_ratio=12.85%)
    Temporal: serial_corr=True, trend=稳定 (+1.12)
    Conditional: high_vol_mape=0.00%, calm_mape=11.29%, direction_acc=96.88%
    Usability: UNRELIABLE | Forecast error may trigger constraints incorrectly. | Recommended action: Use conservative constraints and add a 15% safety margin.

  [Feature] f_PV_RT
    Accuracy: MAE=0.01, RMSE=0.01, MAPE=3.95%, MBE=-0.00, R2=0.999
    Distribution: std=0.01, skew=-0.27, kurtosis=+6.54, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-0.02, P50=0.00, P95=0.02, heavy_tail=True (extreme_ratio=7.99%)
    Temporal: serial_corr=False, trend=稳定 (-0.55)
    Conditional: high_vol_mape=0.00%, calm_mape=2.41%, direction_acc=99.83%
    Usability: RELIABLE | Forecast accuracy satisfies the requirement for a constraint threshold baseline. | Recommended action: Can be used directly to build constraints.

[Batch Summary Rows]

  Period: 20250720
    objective_pred: 116113
    objective_true: 58660.3
    objective_diff: -57453.1
    objective_diff_pct: -49.48
    n_high_sensitivity_constraints: 6
    n_medium_sensitivity_constraints: 6
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 0.876
    total_binding_change: 63
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 67.75
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit', 'C8_DA_POI_export', 'C5_RT_ch_ramp_down']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (-39.88) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 0.875699
    top1_binding_change: 10
    top1_dual_max_change: 68.9248
    top2_constraint: C8_DA_POI_export
    top2_sensitivity: 0.82
    top2_binding_change: 2
    top2_dual_max_change: 322.045
    top3_constraint: C5_RT_ch_ramp_down
    top3_sensitivity: 0.77835
    top3_binding_change: 5
    top3_dual_max_change: 44.5875

  Period: 20250721
    objective_pred: 46698.2
    objective_true: 54762
    objective_diff: 8063.85
    objective_diff_pct: 17.27
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 7
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 0.994
    total_binding_change: 38
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 67.22
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit', 'C8_DA_POI_export', 'C3_RT_ch_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (-63.99) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 0.993742
    top1_binding_change: 6
    top1_dual_max_change: 98.4355
    top2_constraint: C8_DA_POI_export
    top2_sensitivity: 0.88
    top2_binding_change: -3
    top2_dual_max_change: 121.233
    top3_constraint: C3_RT_ch_limit
    top3_sensitivity: 0.704234
    top3_binding_change: 10
    top3_dual_max_change: 26.0586

  Period: 20250722
    objective_pred: 55406.6
    objective_true: 50895.7
    objective_diff: -4510.9
    objective_diff_pct: -8.14
    n_high_sensitivity_constraints: 4
    n_medium_sensitivity_constraints: 7
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 0.946
    total_binding_change: 58
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 82.69
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit', 'C8_DA_POI_export', 'C9_RT_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (-65.05) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 0.946102
    top1_binding_change: 10
    top1_dual_max_change: 86.5256
    top2_constraint: C8_DA_POI_export
    top2_sensitivity: 0.82
    top2_binding_change: -2
    top2_dual_max_change: 314.278
    top3_constraint: C9_RT_POI_export
    top3_sensitivity: 0.759772
    top3_binding_change: -6
    top3_dual_max_change: 39.943

  Period: 20250723
    objective_pred: 92537.6
    objective_true: 62526.8
    objective_diff: -30010.9
    objective_diff_pct: -32.43
    n_high_sensitivity_constraints: 4
    n_medium_sensitivity_constraints: 7
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 1
    total_binding_change: 62
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 69.02
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit', 'C8_DA_POI_export', 'C5_RT_ch_ramp_down']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (-52.70) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 1
    top1_binding_change: 6
    top1_dual_max_change: 103.061
    top2_constraint: C8_DA_POI_export
    top2_sensitivity: 0.76
    top2_binding_change: -1
    top2_dual_max_change: 161.275
    top3_constraint: C5_RT_ch_ramp_down
    top3_sensitivity: 0.723761
    top3_binding_change: 8
    top3_dual_max_change: 30.9404

  Period: 20250724
    objective_pred: 128937
    objective_true: 105243
    objective_diff: -23694.1
    objective_diff_pct: -18.38
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 10
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 0.78
    total_binding_change: 49
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 65.18
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit', 'C4_RT_dis_ramp_down']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (-43.59) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 0.780121
    top1_binding_change: 4
    top1_dual_max_change: 60.0302
    top2_constraint: C4_RT_dis_ramp_down
    top2_sensitivity: 0.707391
    top2_binding_change: 8
    top2_dual_max_change: 26.8477
    top3_constraint: C8_DA_POI_export
    top3_sensitivity: 0.7
    top3_binding_change: 0
    top3_dual_max_change: 205.181

  Period: 20250725
    objective_pred: 188985
    objective_true: 146680
    objective_diff: -42305.2
    objective_diff_pct: -22.39
    n_high_sensitivity_constraints: 6
    n_medium_sensitivity_constraints: 5
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 0.875
    total_binding_change: 54
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 63.62
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit', 'C3_DA_dis_limit', 'C8_DA_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (-33.99) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 0.874709
    top1_binding_change: 8
    top1_dual_max_change: 68.6774
    top2_constraint: C3_DA_dis_limit
    top2_sensitivity: 0.76
    top2_binding_change: -1
    top2_dual_max_change: 138.354
    top3_constraint: C8_DA_POI_export
    top3_sensitivity: 0.76
    top3_binding_change: -1
    top3_dual_max_change: 148.744

  Period: 20250726
    objective_pred: 97077.7
    objective_true: 58799.2
    objective_diff: -38278.4
    objective_diff_pct: -39.43
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 8
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 0.963
    total_binding_change: 56
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 68.48
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit', 'C3_DA_dis_limit', 'C4_RT_dis_ramp_up']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (-55.35) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 0.963083
    top1_binding_change: 8
    top1_dual_max_change: 90.7707
    top2_constraint: C3_DA_dis_limit
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 178.73
    top3_constraint: C4_RT_dis_ramp_up
    top3_sensitivity: 0.726903
    top3_binding_change: 6
    top3_dual_max_change: 31.7258

  Period: 20250727
    objective_pred: 107585
    objective_true: 43799.3
    objective_diff: -63785.7
    objective_diff_pct: -59.29
    n_high_sensitivity_constraints: 4
    n_medium_sensitivity_constraints: 7
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 1
    total_binding_change: 77
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 66.29
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit', 'C8_DA_POI_export', 'C2_RT_dis_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (-31.49) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 1
    top1_binding_change: 11
    top1_dual_max_change: 150.029
    top2_constraint: C8_DA_POI_export
    top2_sensitivity: 0.94
    top2_binding_change: 4
    top2_dual_max_change: 350.914
    top3_constraint: C2_RT_dis_limit
    top3_sensitivity: 0.70696
    top3_binding_change: -11
    top3_dual_max_change: 26.74

  Period: 20250728
    objective_pred: 182355
    objective_true: 163593
    objective_diff: -18762
    objective_diff_pct: -10.29
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 9
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 0.878
    total_binding_change: 26
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 81.83
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (-54.41) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 0.877803
    top1_binding_change: 6
    top1_dual_max_change: 69.4507
    top2_constraint: C8_DA_POI_export
    top2_sensitivity: 0.7
    top2_binding_change: 0
    top2_dual_max_change: 200.668
    top3_constraint: C3_RT_ch_limit
    top3_sensitivity: 0.662198
    top3_binding_change: 5
    top3_dual_max_change: 15.5495

  Period: 20250729
    objective_pred: 223347
    objective_true: 226186
    objective_diff: 2839.38
    objective_diff_pct: 1.27
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 9
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 0.771
    total_binding_change: 42
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 67.05
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit', 'C8_DA_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (-43.07) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 0.770856
    top1_binding_change: 6
    top1_dual_max_change: 42.7139
    top2_constraint: C8_DA_POI_export
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 188.784
    top3_constraint: C3_RT_ch_limit
    top3_sensitivity: 0.686016
    top3_binding_change: 8
    top3_dual_max_change: 21.504

  Period: 20250730
    objective_pred: 218291
    objective_true: 186731
    objective_diff: -31559.6
    objective_diff_pct: -14.46
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 10
    top_sensitive_constraint: C8_DA_POI_export
    top_sensitivity_score: 0.76
    total_binding_change: 30
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 71.75
    overall_diagnosis: Highly sensitive constraints: ['C8_DA_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (-34.28) and is the main trigger of constraint sensitivity
    top1_constraint: C8_DA_POI_export
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 229.05
    top2_constraint: C3_RT_ch_limit
    top2_sensitivity: 0.691978
    top2_binding_change: 7
    top2_dual_max_change: 22.9946
    top3_constraint: C4_DA_ch_limit
    top3_sensitivity: 0.645408
    top3_binding_change: 3
    top3_dual_max_change: 41.3519

  Period: 20250731
    objective_pred: 60751.7
    objective_true: 41592.9
    objective_diff: -19158.8
    objective_diff_pct: -31.54
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 10
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 0.819
    total_binding_change: 67
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 63.17
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit', 'C5_RT_ch_ramp_up']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (-62.93) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 0.819084
    top1_binding_change: 8
    top1_dual_max_change: 54.771
    top2_constraint: C5_RT_ch_ramp_up
    top2_sensitivity: 0.716821
    top2_binding_change: 7
    top2_dual_max_change: 29.2052
    top3_constraint: C2_RT_dis_limit
    top3_sensitivity: 0.67928
    top3_binding_change: -8
    top3_dual_max_change: 19.82

[Detailed Attribution Reports for Top 6 Objective-Impact Periods]

------------------------------------------------------------
Detailed Attribution Report for Period 20250727 (|objective_diff|=63,785.71)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 107,585.03
  Actual scenario: 43,799.32
  Difference: -63,785.71 (-59.3%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C4_DA_ch_limit
      Sensitivity score: 1.000 | Priority: HIGH
      Dual change: max=150.03, mean=17.44
      Active-set change: +11 intervals
      Additional binding intervals in predicted scenario: [0, 1, 7, 8, 9, 10, 11, 12, 13, 14, 15, 22, 23]
      Additional binding intervals in actual scenario: [5, 17]
      Diagnosis: Maximum dual change is 150.0, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 11 more intervals than the actual scenario; Additional binding intervals: [0, 1, 7, 8, 9, 10, 11, 12, 13, 14, 15, 22, 23]

  [2] C8_DA_POI_export
      Sensitivity score: 0.940 | Priority: HIGH
      Dual change: max=350.91, mean=30.16
      Active-set change: +4 intervals
      Additional binding intervals in predicted scenario: [13, 14, 15, 16]
      Diagnosis: Maximum dual change is 350.9, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 4 more intervals than the actual scenario; Additional binding intervals: [13, 14, 15, 16]

  [3] C2_RT_dis_limit
      Sensitivity score: 0.707 | Priority: HIGH
      Dual change: max=26.74, mean=4.37
      Active-set change: -11 intervals
      Additional binding intervals in predicted scenario: [34]
      Additional binding intervals in actual scenario: [9, 15, 16, 17, 19, 23, 25, 27, 29, 30, 40, 46]
      Diagnosis: The actual scenario is binding for 11 more intervals than the forecast scenario

  [4] C5_RT_ch_ramp_down
      Sensitivity score: 0.704 | Priority: HIGH
      Dual change: max=25.95, mean=1.12
      Active-set change: +6 intervals
      Additional binding intervals in predicted scenario: [0, 2, 5, 8, 13, 18, 22, 33]
      Additional binding intervals in actual scenario: [3, 11]
      Diagnosis: The forecast scenario is binding for 6 more intervals than the actual scenario; Additional binding intervals: [0, 2, 5, 8, 13, 18, 22, 33]

  [5] C3_RT_ch_limit
      Sensitivity score: 0.697 | Priority: MEDIUM
      Dual change: max=24.37, mean=2.76
      Active-set change: +19 intervals
      Additional binding intervals in predicted scenario: [0, 5, 11, 12, 13, 15, 17, 19, 21, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 44, 45, 46]
      Additional binding intervals in actual scenario: [6, 8, 10, 34]
      Diagnosis: The forecast scenario is binding for 19 more intervals than the actual scenario; Additional binding intervals: [0, 5, 11, 12, 13, 15, 17, 19, 21, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 44, 45, 46]

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 20.71
    Dominant constraint: C1_DA_PV_balance (contribution 32.8%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 15.26
    Dominant constraint: C5_DA_SOC_dyn_17 (contribution 3.5%)

  SOC_DA:
    Maximum change: 0.92, mean change: 0.37
    Dominant constraint: C5_DA_SOC_dyn_17 (contribution 3.5%)

  P_PV_DA:
    Maximum change: 27.00, mean change: 5.87
    Dominant constraint: C8_DA_POI_export (contribution 42.6%)

  P_PV2B_DA:
    Maximum change: 18.23, mean change: 1.37
    Dominant constraint: C8_DA_POI_export (contribution 71.0%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.46
    Dominant constraint: C1_DA_PV_balance (contribution 29.3%)

  P_dis_RT:
    Maximum change: 50.00, mean change: 12.90
    Dominant constraint: C8_DA_POI_export (contribution 40.3%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 17.79
    Dominant constraint: C5_DA_SOC_dyn_17 (contribution 3.5%)

  SOC_RT:
    Maximum change: 0.49, mean change: 0.19
    Dominant constraint: C5_DA_SOC_dyn_17 (contribution 3.5%)

  P_PV_RT:
    Maximum change: 87.67, mean change: 5.07
    Dominant constraint: C1_RT_PV_balance (contribution 37.3%)

  P_PV2B_RT:
    Maximum change: 50.00, mean change: 2.86
    Dominant constraint: C1_RT_PV_balance (contribution 48.0%)

  P_curt_RT:
    Maximum change: 88.32, mean change: 2.08
    Dominant constraint: C1_RT_PV_balance (contribution 30.5%)

  u_RT:
    Maximum change: 1.00, mean change: 0.35
    Dominant constraint: C8_DA_POI_export (contribution 42.1%)

[Improvement Suggestions]
  Showing top 83 of 83 suggestions

  🔴 [HIGH] C4_DA_ch_limit (sensitivity=1.000)
    Evidence: The forecast scenario is additionally binding for 11 intervals (intervals [0, 1, 7, 8, 9, 10, 11, 12, 13, 14, 15, 22, 23]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 150.0, mean dual change is 17.4, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=-31.49, MAE=66.29
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C4_DA_ch_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically underestimated (bias -31.49); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for underestimation

  🔴 [HIGH] C8_DA_POI_export (sensitivity=0.940)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [13, 14, 15, 16]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 350.9, mean dual change is 30.2, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=-31.49, MAE=66.29
    -> [Relax] Relax the boundary of C8_DA_POI_export moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C8_DA_POI_export in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically underestimated (bias -31.49); introduce an asymmetric margin in C8_DA_POI_export to leave more buffer for underestimation

  🔴 [HIGH] C2_RT_dis_limit (sensitivity=0.707)
    Evidence: The actual scenario is additionally binding for 11 intervals (intervals [9, 15, 16, 17, 19, 23, 25, 27, 29, 30, 40, 46]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked

  🔴 [HIGH] C5_RT_ch_ramp_down (sensitivity=0.704)
    Evidence: The forecast scenario is additionally binding for 6 intervals (intervals [0, 2, 5, 8, 13, 18, 22, 33]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C3_RT_ch_limit (sensitivity=0.697)
    Evidence: The forecast scenario is additionally binding for 19 intervals (intervals [0, 5, 11, 12, 13, 15, 17, 19, 21, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 44, 45, 46]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=-24.60, MAE=30.05
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically underestimated (bias -24.60); introduce an asymmetric margin in C3_RT_ch_limit to leave more buffer for underestimation

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.692)
    Evidence: The forecast scenario is additionally binding for 7 intervals (intervals [9, 17, 19, 24, 27, 38, 46]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_DA, bias=-31.49, MAE=66.29
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_DA is systematically underestimated (bias -31.49); introduce an asymmetric margin in C4_RT_dis_ramp_down to leave more buffer for underestimation

  🟡 [MEDIUM] C9_RT_POI_export (sensitivity=0.665)
    Evidence: The actual scenario is additionally binding for 2 intervals (intervals [34, 38]), indicating that forecast error hid the need for this constraint
    Evidence: Maximum dual change is 61.3, mean dual change is 1.7, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_RT, bias=-24.60, MAE=30.05
    -> [Tighten] Add a safety margin to C9_RT_POI_export to prevent forecast error from causing the constraint to be overlooked
    -> [Objective improvement] Introduce a robustness penalty related to C9_RT_POI_export in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_RT is systematically underestimated (bias -24.60); introduce an asymmetric margin in C9_RT_POI_export to leave more buffer for underestimation

  🟡 [MEDIUM] C4_RT_dis_ramp_up (sensitivity=0.636)
    Evidence: The forecast scenario is additionally binding for 8 intervals (intervals [8, 14, 18, 22, 25, 39, 41, 43]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C3_DA_dis_limit (sensitivity=0.623)
    Evidence: The actual scenario is additionally binding for 2 intervals (intervals [1, 13, 14, 15]), indicating that forecast error hid the need for this constraint
    Evidence: Maximum dual change is 50.8, mean dual change is 8.6, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: f_PV_RT, bias=+0.00, MAE=0.00
    -> [Tighten] Add a safety margin to C3_DA_dis_limit to prevent forecast error from causing the constraint to be overlooked
    -> [Objective improvement] Introduce a robustness penalty related to C3_DA_dis_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] f_PV_RT is systematically overestimated (bias +0.00); introduce an asymmetric margin in C3_DA_dis_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.556)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [4, 6, 10, 17, 19, 31, 46]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C10_RT_POI_import (sensitivity=0.420)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [0, 5, 11, 12, 13, 21, 32]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C10_RT_POI_import moderately to leave buffer against forecast error

  🟢 [LOW] C2_DA_PV_must_offer (sensitivity=0.400)
    Evidence: Maximum dual change is 150.0, mean dual change is 11.9, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=-31.49, MAE=66.29
    -> [Objective improvement] Introduce a robustness penalty related to C2_DA_PV_must_offer in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically underestimated (bias -31.49); introduce an asymmetric margin in C2_DA_PV_must_offer to leave more buffer for underestimation

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 1529.0, mean dual change is 1529.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 1529.0, mean dual change is 1529.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 7779.1, mean dual change is 7779.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 7779.1, mean dual change is 7779.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 7779.1, mean dual change is 7779.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 7779.1, mean dual change is 7779.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 7779.1, mean dual change is 7779.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 7779.1, mean dual change is 7779.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 7779.1, mean dual change is 7779.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 13064.1, mean dual change is 13064.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 13064.1, mean dual change is 13064.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 13064.1, mean dual change is 13064.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 8213.7, mean dual change is 8213.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 13064.1, mean dual change is 13064.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 13064.1, mean dual change is 13064.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 8213.7, mean dual change is 8213.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 8213.7, mean dual change is 8213.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 8213.7, mean dual change is 8213.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 8213.7, mean dual change is 8213.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 8213.7, mean dual change is 8213.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 7779.1, mean dual change is 7779.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 7779.1, mean dual change is 7779.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 4700.6, mean dual change is 4700.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 4700.6, mean dual change is 4700.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 4700.6, mean dual change is 4700.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 4700.6, mean dual change is 4700.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 4700.6, mean dual change is 4700.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 4700.6, mean dual change is 4700.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 4700.6, mean dual change is 4700.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 3440.7, mean dual change is 3440.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 3440.7, mean dual change is 3440.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 3440.7, mean dual change is 3440.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 3440.7, mean dual change is 3440.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 3440.7, mean dual change is 3440.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 4700.6, mean dual change is 4700.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 3440.7, mean dual change is 3440.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 3440.7, mean dual change is 3440.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 3440.7, mean dual change is 3440.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 804.6, mean dual change is 804.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 804.6, mean dual change is 804.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 804.6, mean dual change is 804.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 804.6, mean dual change is 804.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 804.6, mean dual change is 804.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 804.6, mean dual change is 804.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 804.6, mean dual change is 804.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 4700.6, mean dual change is 4700.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 804.6, mean dual change is 804.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 804.6, mean dual change is 804.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 804.6, mean dual change is 804.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 804.6, mean dual change is 804.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 5570.8, mean dual change is 5570.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 5570.8, mean dual change is 5570.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 5570.8, mean dual change is 5570.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 5570.8, mean dual change is 5570.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 5570.8, mean dual change is 5570.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 5570.8, mean dual change is 5570.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 4700.6, mean dual change is 4700.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 5570.8, mean dual change is 5570.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 5570.8, mean dual change is 5570.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 5570.8, mean dual change is 5570.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 5570.8, mean dual change is 5570.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 6315.0, mean dual change is 6315.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 6315.0, mean dual change is 6315.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 6315.0, mean dual change is 6315.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 4700.6, mean dual change is 4700.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 4700.6, mean dual change is 4700.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 4700.6, mean dual change is 4700.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 4700.6, mean dual change is 4700.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 4700.6, mean dual change is 4700.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C9_DA_POI_import (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0, 7]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C9_DA_POI_import moderately to leave buffer against forecast error

  🟢 [LOW] C1_DA_PV_balance (sensitivity=0.302)
    Evidence: Maximum dual change is 75.6, mean dual change is 46.0, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: f_PV_DA, bias=+0.05, MAE=0.05
    -> [Objective improvement] Introduce a robustness penalty related to C1_DA_PV_balance in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] f_PV_DA is systematically overestimated (bias +0.05); introduce an asymmetric margin in C1_DA_PV_balance to leave more buffer for overestimation

[Overall Diagnosis]
  Highly sensitive constraints: ['C4_DA_ch_limit', 'C8_DA_POI_export', 'C2_RT_dis_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (-31.49) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250720 (|objective_diff|=57,453.09)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 116,113.39
  Actual scenario: 58,660.30
  Difference: -57,453.09 (-49.5%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C4_DA_ch_limit
      Sensitivity score: 0.876 | Priority: HIGH
      Dual change: max=68.92, mean=15.00
      Active-set change: +10 intervals
      Additional binding intervals in predicted scenario: [0, 1, 2, 8, 9, 10, 11, 12, 13, 22, 23]
      Additional binding intervals in actual scenario: [15]
      Diagnosis: Maximum dual change is 68.9, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 10 more intervals than the actual scenario; Additional binding intervals: [0, 1, 2, 8, 9, 10, 11, 12, 13, 22, 23]

  [2] C8_DA_POI_export
      Sensitivity score: 0.820 | Priority: HIGH
      Dual change: max=322.04, mean=28.02
      Active-set change: +2 intervals
      Additional binding intervals in predicted scenario: [13, 14]
      Diagnosis: Maximum dual change is 322.0, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 2 more intervals than the actual scenario; Additional binding intervals: [13, 14]

  [3] C5_RT_ch_ramp_down
      Sensitivity score: 0.778 | Priority: HIGH
      Dual change: max=44.59, mean=1.76
      Active-set change: +5 intervals
      Additional binding intervals in predicted scenario: [0, 2, 10, 14, 21, 23, 45]
      Additional binding intervals in actual scenario: [13, 22]
      Diagnosis: The forecast scenario is binding for 5 more intervals than the actual scenario; Additional binding intervals: [0, 2, 10, 14, 21, 23, 45]

  [4] C4_RT_dis_ramp_up
      Sensitivity score: 0.741 | Priority: HIGH
      Dual change: max=35.30, mean=1.69
      Active-set change: +7 intervals
      Additional binding intervals in predicted scenario: [2, 5, 14, 18, 21, 25, 45]
      Diagnosis: The forecast scenario is binding for 7 more intervals than the actual scenario; Additional binding intervals: [2, 5, 14, 18, 21, 25, 45]

  [5] C2_RT_dis_limit
      Sensitivity score: 0.718 | Priority: HIGH
      Dual change: max=29.57, mean=3.38
      Active-set change: -9 intervals
      Additional binding intervals in predicted scenario: [40, 41]
      Additional binding intervals in actual scenario: [3, 6, 7, 15, 19, 22, 25, 26, 27, 46, 47]
      Diagnosis: The actual scenario is binding for 9 more intervals than the forecast scenario

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 14.02
    Dominant constraint: C1_DA_PV_balance (contribution 43.1%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 15.09
    Dominant constraint: C5_DA_SOC_dyn_0 (contribution 2.9%)

  SOC_DA:
    Maximum change: 0.81, mean change: 0.21
    Dominant constraint: C5_DA_SOC_dyn_0 (contribution 2.9%)

  P_PV_DA:
    Maximum change: 45.01, mean change: 5.34
    Dominant constraint: C1_DA_PV_balance (contribution 4.3%)

  P_PV2B_DA:
    Maximum change: 50.00, mean change: 2.70
    Dominant constraint: C1_DA_PV_balance (contribution 46.1%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.33
    Dominant constraint: C1_DA_PV_balance (contribution 43.6%)

  P_dis_RT:
    Maximum change: 30.00, mean change: 6.51
    Dominant constraint: C8_DA_POI_export (contribution 32.8%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 10.25
    Dominant constraint: C5_DA_SOC_dyn_0 (contribution 2.9%)

  SOC_RT:
    Maximum change: 0.24, mean change: 0.07
    Dominant constraint: C5_DA_SOC_dyn_0 (contribution 2.8%)

  P_PV_RT:
    Maximum change: 24.47, mean change: 2.35
    Dominant constraint: C5_DA_SOC_dyn_0 (contribution 2.7%)

  P_PV2B_RT:
    Maximum change: 21.30, mean change: 1.62
    Dominant constraint: C1_DA_PV_balance (contribution 22.2%)

  P_curt_RT:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  u_RT:
    Maximum change: 1.00, mean change: 0.23
    Dominant constraint: C8_DA_POI_export (contribution 31.9%)

[Improvement Suggestions]
  Showing top 82 of 82 suggestions

  🔴 [HIGH] C4_DA_ch_limit (sensitivity=0.876)
    Evidence: The forecast scenario is additionally binding for 10 intervals (intervals [0, 1, 2, 8, 9, 10, 11, 12, 13, 22, 23]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 68.9, mean dual change is 15.0, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=-39.88, MAE=67.75
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C4_DA_ch_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically underestimated (bias -39.88); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for underestimation

  🔴 [HIGH] C8_DA_POI_export (sensitivity=0.820)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [13, 14]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 322.0, mean dual change is 28.0, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=-39.88, MAE=67.75
    -> [Relax] Relax the boundary of C8_DA_POI_export moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C8_DA_POI_export in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically underestimated (bias -39.88); introduce an asymmetric margin in C8_DA_POI_export to leave more buffer for underestimation

  🔴 [HIGH] C5_RT_ch_ramp_down (sensitivity=0.778)
    Evidence: The forecast scenario is additionally binding for 5 intervals (intervals [0, 2, 10, 14, 21, 23, 45]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error

  🔴 [HIGH] C4_RT_dis_ramp_up (sensitivity=0.741)
    Evidence: The forecast scenario is additionally binding for 7 intervals (intervals [2, 5, 14, 18, 21, 25, 45]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error

  🔴 [HIGH] C2_RT_dis_limit (sensitivity=0.718)
    Evidence: The actual scenario is additionally binding for 9 intervals (intervals [3, 6, 7, 15, 19, 22, 25, 26, 27, 46, 47]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked

  🔴 [HIGH] C3_RT_ch_limit (sensitivity=0.704)
    Evidence: The forecast scenario is additionally binding for 14 intervals (intervals [0, 3, 6, 7, 9, 10, 13, 15, 17, 19, 23, 25, 26, 27, 28, 46, 47]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: f_PV_DA, bias=+0.03, MAE=0.03
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] f_PV_DA is systematically overestimated (bias +0.03); introduce an asymmetric margin in C3_RT_ch_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.685)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [7, 11, 15, 19, 22, 44]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 51.2, mean dual change is 1.7, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: f_PV_DA, bias=+0.03, MAE=0.03
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C5_RT_ch_ramp_up in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] f_PV_DA is systematically overestimated (bias +0.03); introduce an asymmetric margin in C5_RT_ch_ramp_up to leave more buffer for overestimation

  🟡 [MEDIUM] C3_DA_dis_limit (sensitivity=0.641)
    Evidence: The actual scenario is additionally binding for 2 intervals (intervals [1, 11, 13]), indicating that forecast error hid the need for this constraint
    Evidence: Maximum dual change is 55.3, mean dual change is 6.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Tighten] Add a safety margin to C3_DA_dis_limit to prevent forecast error from causing the constraint to be overlooked
    -> [Objective improvement] Introduce a robustness penalty related to C3_DA_dis_limit in the objective to reduce sensitivity to forecast error

  🟡 [MEDIUM] C9_RT_POI_export (sensitivity=0.572)
    Evidence: The actual scenario is additionally binding for 2 intervals (intervals [31, 40]), indicating that forecast error hid the need for this constraint
    Evidence: Related forecast error: lambda_RT, bias=-28.44, MAE=34.56
    -> [Tighten] Add a safety margin to C9_RT_POI_export to prevent forecast error from causing the constraint to be overlooked
    -> [Asymmetric constraint] lambda_RT is systematically underestimated (bias -28.44); introduce an asymmetric margin in C9_RT_POI_export to leave more buffer for underestimation

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.550)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [3, 15, 19, 22, 43]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C10_RT_POI_import (sensitivity=0.480)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [0, 9, 10, 13, 17]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C10_RT_POI_import moderately to leave buffer against forecast error

  🟡 [MEDIUM] C9_DA_POI_import (sensitivity=0.420)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [0, 2, 8]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C9_DA_POI_import moderately to leave buffer against forecast error

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 12801.3, mean dual change is 12801.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 12801.3, mean dual change is 12801.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 8969.1, mean dual change is 8969.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 8969.1, mean dual change is 8969.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 8969.1, mean dual change is 8969.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 8052.5, mean dual change is 8052.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 10226.3, mean dual change is 10226.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 10226.3, mean dual change is 10226.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 10226.3, mean dual change is 10226.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 10226.3, mean dual change is 10226.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 10226.3, mean dual change is 10226.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 10226.3, mean dual change is 10226.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 12801.3, mean dual change is 12801.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 10226.3, mean dual change is 10226.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 10226.3, mean dual change is 10226.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 12801.3, mean dual change is 12801.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 12801.3, mean dual change is 12801.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 12801.3, mean dual change is 12801.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 11030.6, mean dual change is 11030.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 11030.6, mean dual change is 11030.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 11030.6, mean dual change is 11030.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 8969.1, mean dual change is 8969.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 4458.9, mean dual change is 4458.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 4458.9, mean dual change is 4458.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 4458.9, mean dual change is 4458.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 4458.9, mean dual change is 4458.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 4458.9, mean dual change is 4458.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 4458.9, mean dual change is 4458.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 4458.9, mean dual change is 4458.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 4458.9, mean dual change is 4458.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 4458.9, mean dual change is 4458.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 4458.9, mean dual change is 4458.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 4458.9, mean dual change is 4458.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 4458.9, mean dual change is 4458.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 4458.9, mean dual change is 4458.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 4458.9, mean dual change is 4458.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 4458.9, mean dual change is 4458.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 4458.9, mean dual change is 4458.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 4458.9, mean dual change is 4458.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 4458.9, mean dual change is 4458.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 1605.0, mean dual change is 1605.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 1605.0, mean dual change is 1605.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 1605.0, mean dual change is 1605.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 1605.0, mean dual change is 1605.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 4961.3, mean dual change is 4961.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 4458.9, mean dual change is 4458.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 4961.3, mean dual change is 4961.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 4961.3, mean dual change is 4961.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 4961.3, mean dual change is 4961.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 4961.3, mean dual change is 4961.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 4961.3, mean dual change is 4961.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 4961.3, mean dual change is 4961.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 4961.3, mean dual change is 4961.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 4961.3, mean dual change is 4961.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 4961.3, mean dual change is 4961.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 4961.3, mean dual change is 4961.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 4458.9, mean dual change is 4458.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 4961.3, mean dual change is 4961.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 4961.3, mean dual change is 4961.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 4961.3, mean dual change is 4961.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 4961.3, mean dual change is 4961.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 4961.3, mean dual change is 4961.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 4475.9, mean dual change is 4475.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 4475.9, mean dual change is 4475.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_47 (sensitivity=0.400)
    Evidence: Maximum dual change is 4475.9, mean dual change is 4475.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_47 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 4458.9, mean dual change is 4458.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 4458.9, mean dual change is 4458.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 4458.9, mean dual change is 4458.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 4458.9, mean dual change is 4458.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 4458.9, mean dual change is 4458.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

[Overall Diagnosis]
  Highly sensitive constraints: ['C4_DA_ch_limit', 'C8_DA_POI_export', 'C5_RT_ch_ramp_down']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (-39.88) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250725 (|objective_diff|=42,305.24)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 188,984.90
  Actual scenario: 146,679.66
  Difference: -42,305.24 (-22.4%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C4_DA_ch_limit
      Sensitivity score: 0.875 | Priority: HIGH
      Dual change: max=68.68, mean=12.51
      Active-set change: +8 intervals
      Additional binding intervals in predicted scenario: [0, 1, 2, 7, 8, 9, 10, 15, 18, 22, 23]
      Additional binding intervals in actual scenario: [12, 13, 14]
      Diagnosis: Maximum dual change is 68.7, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 8 more intervals than the actual scenario; Additional binding intervals: [0, 1, 2, 7, 8, 9, 10, 15, 18, 22, 23]

  [2] C3_DA_dis_limit
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=138.35, mean=15.10
      Active-set change: -1 intervals
      Additional binding intervals in predicted scenario: [11, 12, 13, 14]
      Additional binding intervals in actual scenario: [1, 8, 10, 15, 18]
      Diagnosis: Maximum dual change is 138.4, indicating that forecast error materially changed the marginal value of this constraint; The actual scenario is binding for 1 more intervals than the forecast scenario

  [3] C8_DA_POI_export
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=148.74, mean=20.26
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [12]
      Diagnosis: Maximum dual change is 148.7, indicating that forecast error materially changed the marginal value of this constraint; The actual scenario is binding for 1 more intervals than the forecast scenario

  [4] C5_RT_ch_ramp_up
      Sensitivity score: 0.728 | Priority: HIGH
      Dual change: max=32.07, mean=2.11
      Active-set change: +5 intervals
      Additional binding intervals in predicted scenario: [1, 3, 9, 14, 29, 31]
      Additional binding intervals in actual scenario: [15]
      Diagnosis: The forecast scenario is binding for 5 more intervals than the actual scenario; Additional binding intervals: [1, 3, 9, 14, 29, 31]

  [5] C3_RT_ch_limit
      Sensitivity score: 0.728 | Priority: HIGH
      Dual change: max=32.05, mean=2.82
      Active-set change: +11 intervals
      Additional binding intervals in predicted scenario: [1, 4, 5, 13, 14, 16, 17, 29, 33, 38, 39, 41, 42, 43, 44]
      Additional binding intervals in actual scenario: [8, 10, 11, 19]
      Diagnosis: The forecast scenario is binding for 11 more intervals than the actual scenario; Additional binding intervals: [1, 4, 5, 13, 14, 16, 17, 29, 33, 38, 39, 41, 42, 43, 44]

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 14.16
    Dominant constraint: C1_DA_PV_balance (contribution 50.1%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 10.93
    Dominant constraint: C5_DA_SOC_dyn_11 (contribution 2.7%)

  SOC_DA:
    Maximum change: 0.54, mean change: 0.27
    Dominant constraint: C5_DA_SOC_dyn_11 (contribution 2.7%)

  P_PV_DA:
    Maximum change: 23.75, mean change: 4.80
    Dominant constraint: C1_DA_PV_balance (contribution 49.5%)

  P_PV2B_DA:
    Maximum change: 21.66, mean change: 1.36
    Dominant constraint: C1_DA_PV_balance (contribution 43.4%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.46
    Dominant constraint: C1_DA_PV_balance (contribution 53.8%)

  P_dis_RT:
    Maximum change: 50.00, mean change: 7.95
    Dominant constraint: C1_DA_PV_balance (contribution 48.9%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 13.71
    Dominant constraint: C5_DA_SOC_dyn_11 (contribution 2.7%)

  SOC_RT:
    Maximum change: 0.49, mean change: 0.12
    Dominant constraint: C5_DA_SOC_dyn_11 (contribution 2.7%)

  P_PV_RT:
    Maximum change: 110.09, mean change: 6.69
    Dominant constraint: C1_RT_PV_balance (contribution 39.6%)

  P_PV2B_RT:
    Maximum change: 39.07, mean change: 2.77
    Dominant constraint: C1_RT_PV_balance (contribution 53.3%)

  P_curt_RT:
    Maximum change: 103.11, mean change: 6.08
    Dominant constraint: C1_RT_PV_balance (contribution 43.4%)

  u_RT:
    Maximum change: 1.00, mean change: 0.23
    Dominant constraint: C1_DA_PV_balance (contribution 42.6%)

[Improvement Suggestions]
  Showing top 85 of 85 suggestions

  🔴 [HIGH] C4_DA_ch_limit (sensitivity=0.875)
    Evidence: The forecast scenario is additionally binding for 8 intervals (intervals [0, 1, 2, 7, 8, 9, 10, 15, 18, 22, 23]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 68.7, mean dual change is 12.5, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=-33.99, MAE=63.62
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C4_DA_ch_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically underestimated (bias -33.99); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for underestimation

  🔴 [HIGH] C3_DA_dis_limit (sensitivity=0.760)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [1, 8, 10, 15, 18]), indicating that forecast error hid the need for this constraint
    Evidence: Maximum dual change is 138.4, mean dual change is 15.1, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=-33.99, MAE=63.62
    -> [Tighten] Add a safety margin to C3_DA_dis_limit to prevent forecast error from causing the constraint to be overlooked
    -> [Objective improvement] Introduce a robustness penalty related to C3_DA_dis_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically underestimated (bias -33.99); introduce an asymmetric margin in C3_DA_dis_limit to leave more buffer for underestimation

  🔴 [HIGH] C8_DA_POI_export (sensitivity=0.760)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [12]), indicating that forecast error hid the need for this constraint
    Evidence: Maximum dual change is 148.7, mean dual change is 20.3, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=-33.99, MAE=63.62
    -> [Tighten] Add a safety margin to C8_DA_POI_export to prevent forecast error from causing the constraint to be overlooked
    -> [Objective improvement] Introduce a robustness penalty related to C8_DA_POI_export in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically underestimated (bias -33.99); introduce an asymmetric margin in C8_DA_POI_export to leave more buffer for underestimation

  🔴 [HIGH] C5_RT_ch_ramp_up (sensitivity=0.728)
    Evidence: The forecast scenario is additionally binding for 5 intervals (intervals [1, 3, 9, 14, 29, 31]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error

  🔴 [HIGH] C3_RT_ch_limit (sensitivity=0.728)
    Evidence: The forecast scenario is additionally binding for 11 intervals (intervals [1, 4, 5, 13, 14, 16, 17, 29, 33, 38, 39, 41, 42, 43, 44]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error

  🔴 [HIGH] C2_RT_dis_limit (sensitivity=0.714)
    Evidence: The actual scenario is additionally binding for 10 intervals (intervals [1, 9, 12, 14, 20, 22, 29, 38, 39, 41, 42, 46]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked

  🟡 [MEDIUM] C5_RT_ch_ramp_down (sensitivity=0.691)
    Evidence: The forecast scenario is additionally binding for 5 intervals (intervals [0, 5, 7, 11, 18, 33, 44]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=-28.50, MAE=29.92
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically underestimated (bias -28.50); introduce an asymmetric margin in C5_RT_ch_ramp_down to leave more buffer for underestimation

  🟡 [MEDIUM] C9_RT_POI_export (sensitivity=0.672)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [38, 39, 40, 41]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=-28.50, MAE=29.92
    -> [Relax] Relax the boundary of C9_RT_POI_export moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically underestimated (bias -28.50); introduce an asymmetric margin in C9_RT_POI_export to leave more buffer for underestimation

  🟡 [MEDIUM] C4_RT_dis_ramp_up (sensitivity=0.559)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [8, 11, 22, 44]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.508)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [9, 14, 21, 41]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C9_DA_POI_import (sensitivity=0.480)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [0, 2, 7, 9]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C9_DA_POI_import moderately to leave buffer against forecast error

  🟢 [LOW] C1_DA_PV_balance (sensitivity=0.400)
    Evidence: Maximum dual change is 126.1, mean dual change is 55.0, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: f_PV_RT, bias=+0.00, MAE=0.01
    -> [Objective improvement] Introduce a robustness penalty related to C1_DA_PV_balance in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] f_PV_RT is systematically overestimated (bias +0.00); introduce an asymmetric margin in C1_DA_PV_balance to leave more buffer for overestimation

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 3200.3, mean dual change is 3200.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 3200.3, mean dual change is 3200.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 8046.1, mean dual change is 8046.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 12530.6, mean dual change is 12530.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 12530.6, mean dual change is 12530.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 12530.6, mean dual change is 12530.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 12530.6, mean dual change is 12530.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 12530.6, mean dual change is 12530.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 12530.6, mean dual change is 12530.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 12530.6, mean dual change is 12530.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 12530.6, mean dual change is 12530.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 12530.6, mean dual change is 12530.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 9839.6, mean dual change is 9839.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 12530.6, mean dual change is 12530.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 12530.6, mean dual change is 12530.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 2635.6, mean dual change is 2635.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 2635.6, mean dual change is 2635.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 9839.6, mean dual change is 9839.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 9839.6, mean dual change is 9839.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 9839.6, mean dual change is 9839.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 9839.6, mean dual change is 9839.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 9839.6, mean dual change is 9839.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 9839.6, mean dual change is 9839.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 9839.6, mean dual change is 9839.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 2923.7, mean dual change is 2923.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 2923.7, mean dual change is 2923.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 4058.0, mean dual change is 4058.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 4058.0, mean dual change is 4058.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 4058.0, mean dual change is 4058.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 4058.0, mean dual change is 4058.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 4058.0, mean dual change is 4058.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 4058.0, mean dual change is 4058.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 4058.0, mean dual change is 4058.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 4058.0, mean dual change is 4058.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 4058.0, mean dual change is 4058.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 4058.0, mean dual change is 4058.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 4058.0, mean dual change is 4058.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 4058.0, mean dual change is 4058.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 4058.0, mean dual change is 4058.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 4058.0, mean dual change is 4058.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 4058.0, mean dual change is 4058.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 4058.0, mean dual change is 4058.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 4058.0, mean dual change is 4058.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 4058.0, mean dual change is 4058.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 4058.0, mean dual change is 4058.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 4058.0, mean dual change is 4058.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 3171.0, mean dual change is 3171.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 4058.0, mean dual change is 4058.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 5775.5, mean dual change is 5775.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 5775.5, mean dual change is 5775.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 5775.5, mean dual change is 5775.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 5775.5, mean dual change is 5775.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 5775.5, mean dual change is 5775.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 5775.5, mean dual change is 5775.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 5775.5, mean dual change is 5775.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 5775.5, mean dual change is 5775.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 5775.5, mean dual change is 5775.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 5775.5, mean dual change is 5775.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 4058.0, mean dual change is 4058.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 5775.5, mean dual change is 5775.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 5775.5, mean dual change is 5775.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 5775.5, mean dual change is 5775.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 5775.5, mean dual change is 5775.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 5775.5, mean dual change is 5775.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 5775.5, mean dual change is 5775.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 5775.5, mean dual change is 5775.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_47 (sensitivity=0.400)
    Evidence: Maximum dual change is 5775.5, mean dual change is 5775.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_47 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 4058.0, mean dual change is 4058.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 4058.0, mean dual change is 4058.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 4058.0, mean dual change is 4058.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 4058.0, mean dual change is 4058.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 4058.0, mean dual change is 4058.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C10_RT_POI_import (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [8, 9, 10, 11, 12]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C10_RT_POI_import to prevent forecast error from causing the constraint to be overlooked

[Overall Diagnosis]
  Highly sensitive constraints: ['C4_DA_ch_limit', 'C3_DA_dis_limit', 'C8_DA_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (-33.99) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250726 (|objective_diff|=38,278.44)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 97,077.66
  Actual scenario: 58,799.22
  Difference: -38,278.44 (-39.4%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C4_DA_ch_limit
      Sensitivity score: 0.963 | Priority: HIGH
      Dual change: max=90.77, mean=17.20
      Active-set change: +8 intervals
      Additional binding intervals in predicted scenario: [0, 1, 2, 6, 8, 9, 10, 12, 13, 22, 23]
      Additional binding intervals in actual scenario: [5, 14, 16]
      Diagnosis: Maximum dual change is 90.8, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 8 more intervals than the actual scenario; Additional binding intervals: [0, 1, 2, 6, 8, 9, 10, 12, 13, 22, 23]

  [2] C3_DA_dis_limit
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=178.73, mean=14.11
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [14, 15, 16]
      Additional binding intervals in actual scenario: [1, 13]
      Diagnosis: Maximum dual change is 178.7, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [14, 15, 16]

  [3] C4_RT_dis_ramp_up
      Sensitivity score: 0.727 | Priority: HIGH
      Dual change: max=31.73, mean=1.71
      Active-set change: +6 intervals
      Additional binding intervals in predicted scenario: [4, 6, 13, 16, 23, 42]
      Diagnosis: The forecast scenario is binding for 6 more intervals than the actual scenario; Additional binding intervals: [4, 6, 13, 16, 23, 42]

  [4] C8_DA_POI_export
      Sensitivity score: 0.692 | Priority: MEDIUM
      Dual change: max=97.93, mean=13.59
      Active-set change: +0 intervals
      Additional binding intervals in predicted scenario: [13, 14]
      Additional binding intervals in actual scenario: [15, 16]
      Diagnosis: Maximum dual change is 97.9, indicating that forecast error materially changed the marginal value of this constraint

  [5] C5_RT_ch_ramp_up
      Sensitivity score: 0.673 | Priority: MEDIUM
      Dual change: max=18.29, mean=1.37
      Active-set change: +10 intervals
      Additional binding intervals in predicted scenario: [1, 5, 7, 10, 14, 18, 21, 28, 33, 36, 39]
      Additional binding intervals in actual scenario: [12]
      Diagnosis: The forecast scenario is binding for 10 more intervals than the actual scenario; Additional binding intervals: [1, 5, 7, 10, 14, 18, 21, 28, 33, 36, 39]

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 15.60
    Dominant constraint: C1_DA_PV_balance (contribution 32.6%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 14.67
    Dominant constraint: C5_DA_SOC_dyn_2 (contribution 2.7%)

  SOC_DA:
    Maximum change: 0.73, mean change: 0.27
    Dominant constraint: C5_DA_SOC_dyn_2 (contribution 2.7%)

  P_PV_DA:
    Maximum change: 32.97, mean change: 5.47
    Dominant constraint: C1_DA_PV_balance (contribution 39.3%)

  P_PV2B_DA:
    Maximum change: 50.00, mean change: 4.04
    Dominant constraint: C1_DA_PV_balance (contribution 41.4%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.42
    Dominant constraint: C1_DA_PV_balance (contribution 34.6%)

  P_dis_RT:
    Maximum change: 50.00, mean change: 12.15
    Dominant constraint: C1_DA_PV_balance (contribution 24.6%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 14.29
    Dominant constraint: C1_DA_PV_balance (contribution 36.7%)

  SOC_RT:
    Maximum change: 0.68, mean change: 0.26
    Dominant constraint: C1_DA_PV_balance (contribution 33.9%)

  P_PV_RT:
    Maximum change: 87.30, mean change: 8.47
    Dominant constraint: C1_RT_PV_balance (contribution 67.2%)

  P_PV2B_RT:
    Maximum change: 50.00, mean change: 3.10
    Dominant constraint: C1_RT_PV_balance (contribution 78.7%)

  P_curt_RT:
    Maximum change: 84.73, mean change: 4.99
    Dominant constraint: C1_RT_PV_balance (contribution 64.6%)

  u_RT:
    Maximum change: 1.00, mean change: 0.42
    Dominant constraint: C1_DA_PV_balance (contribution 29.4%)

[Improvement Suggestions]
  Showing top 84 of 84 suggestions

  🔴 [HIGH] C4_DA_ch_limit (sensitivity=0.963)
    Evidence: The forecast scenario is additionally binding for 8 intervals (intervals [0, 1, 2, 6, 8, 9, 10, 12, 13, 22, 23]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 90.8, mean dual change is 17.2, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=-55.35, MAE=68.48
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C4_DA_ch_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically underestimated (bias -55.35); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for underestimation

  🔴 [HIGH] C3_DA_dis_limit (sensitivity=0.760)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [14, 15, 16]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 178.7, mean dual change is 14.1, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=-55.35, MAE=68.48
    -> [Relax] Relax the boundary of C3_DA_dis_limit moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C3_DA_dis_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically underestimated (bias -55.35); introduce an asymmetric margin in C3_DA_dis_limit to leave more buffer for underestimation

  🔴 [HIGH] C4_RT_dis_ramp_up (sensitivity=0.727)
    Evidence: The forecast scenario is additionally binding for 6 intervals (intervals [4, 6, 13, 16, 23, 42]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C8_DA_POI_export (sensitivity=0.692)
    Evidence: Maximum dual change is 97.9, mean dual change is 13.6, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=-55.35, MAE=68.48
    -> [Objective improvement] Introduce a robustness penalty related to C8_DA_POI_export in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically underestimated (bias -55.35); introduce an asymmetric margin in C8_DA_POI_export to leave more buffer for underestimation

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.673)
    Evidence: The forecast scenario is additionally binding for 10 intervals (intervals [1, 5, 7, 10, 14, 18, 21, 28, 33, 36, 39]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C3_RT_ch_limit (sensitivity=0.671)
    Evidence: The forecast scenario is additionally binding for 9 intervals (intervals [3, 11, 12, 16, 17, 19, 32, 34, 36, 43, 45, 46, 47]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=-29.11, MAE=32.21
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically underestimated (bias -29.11); introduce an asymmetric margin in C3_RT_ch_limit to leave more buffer for underestimation

  🟡 [MEDIUM] C5_RT_ch_ramp_down (sensitivity=0.641)
    Evidence: The forecast scenario is additionally binding for 10 intervals (intervals [2, 4, 6, 12, 19, 22, 29, 34, 37, 40]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=-29.11, MAE=32.21
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically underestimated (bias -29.11); introduce an asymmetric margin in C5_RT_ch_ramp_down to leave more buffer for underestimation

  🟡 [MEDIUM] C9_RT_POI_export (sensitivity=0.585)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [25, 28, 30, 31, 32, 36]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C9_RT_POI_export moderately to leave buffer against forecast error

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.575)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [5, 7, 14, 17, 21]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C2_RT_dis_limit (sensitivity=0.558)
    Evidence: The actual scenario is additionally binding for 2 intervals (intervals [3, 5, 7, 14, 16, 17, 23, 25, 32, 36]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked

  🟡 [MEDIUM] C9_DA_POI_import (sensitivity=0.420)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [0, 2, 8]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C9_DA_POI_import moderately to leave buffer against forecast error

  🟢 [LOW] C1_DA_PV_balance (sensitivity=0.400)
    Evidence: Maximum dual change is 116.8, mean dual change is 50.8, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: f_PV_RT, bias=-0.00, MAE=0.00
    -> [Objective improvement] Introduce a robustness penalty related to C1_DA_PV_balance in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] f_PV_RT is systematically underestimated (bias -0.00); introduce an asymmetric margin in C1_DA_PV_balance to leave more buffer for underestimation

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 122.3, mean dual change is 122.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 122.3, mean dual change is 122.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 11420.2, mean dual change is 11420.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 11420.2, mean dual change is 11420.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 10757.9, mean dual change is 10757.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 10757.9, mean dual change is 10757.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 13175.5, mean dual change is 13175.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 13175.5, mean dual change is 13175.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 13175.5, mean dual change is 13175.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 13175.5, mean dual change is 13175.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 13175.5, mean dual change is 13175.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 13175.5, mean dual change is 13175.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 15511.1, mean dual change is 15511.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 13175.5, mean dual change is 13175.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 11426.7, mean dual change is 11426.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 15511.1, mean dual change is 15511.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 15511.1, mean dual change is 15511.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 15511.1, mean dual change is 15511.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 15511.1, mean dual change is 15511.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 15511.1, mean dual change is 15511.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 15511.1, mean dual change is 15511.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 11420.2, mean dual change is 11420.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 6270.2, mean dual change is 6270.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 6270.2, mean dual change is 6270.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 6270.2, mean dual change is 6270.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 6270.2, mean dual change is 6270.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 6270.2, mean dual change is 6270.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 6270.2, mean dual change is 6270.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 6270.2, mean dual change is 6270.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 6270.2, mean dual change is 6270.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 6270.2, mean dual change is 6270.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 6270.2, mean dual change is 6270.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 6270.2, mean dual change is 6270.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 6270.2, mean dual change is 6270.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 6270.2, mean dual change is 6270.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 6270.2, mean dual change is 6270.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 6960.7, mean dual change is 6960.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 6960.7, mean dual change is 6960.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 6960.7, mean dual change is 6960.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 6960.7, mean dual change is 6960.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 6960.7, mean dual change is 6960.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 6960.7, mean dual change is 6960.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 6960.7, mean dual change is 6960.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 6960.7, mean dual change is 6960.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 6960.7, mean dual change is 6960.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 6270.2, mean dual change is 6270.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 6960.7, mean dual change is 6960.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 6960.7, mean dual change is 6960.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 6960.7, mean dual change is 6960.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 6960.7, mean dual change is 6960.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 6960.7, mean dual change is 6960.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 6960.7, mean dual change is 6960.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 6960.7, mean dual change is 6960.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 6960.7, mean dual change is 6960.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 6960.7, mean dual change is 6960.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 6960.7, mean dual change is 6960.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 6270.2, mean dual change is 6270.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 6960.7, mean dual change is 6960.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 6960.7, mean dual change is 6960.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 6960.7, mean dual change is 6960.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 6960.7, mean dual change is 6960.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 6960.7, mean dual change is 6960.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 1923.2, mean dual change is 1923.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 1923.2, mean dual change is 1923.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_47 (sensitivity=0.400)
    Evidence: Maximum dual change is 1923.2, mean dual change is 1923.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_47 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 6270.2, mean dual change is 6270.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 6270.2, mean dual change is 6270.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 6270.2, mean dual change is 6270.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 6270.2, mean dual change is 6270.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 6270.2, mean dual change is 6270.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C2_DA_PV_must_offer (sensitivity=0.395)
    Evidence: Maximum dual change is 98.8, mean dual change is 13.6, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=-55.35, MAE=68.48
    -> [Objective improvement] Introduce a robustness penalty related to C2_DA_PV_must_offer in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically underestimated (bias -55.35); introduce an asymmetric margin in C2_DA_PV_must_offer to leave more buffer for underestimation

  🟢 [LOW] C10_RT_POI_import (sensitivity=0.378)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [5, 6, 7, 8, 14]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C10_RT_POI_import to prevent forecast error from causing the constraint to be overlooked

[Overall Diagnosis]
  Highly sensitive constraints: ['C4_DA_ch_limit', 'C3_DA_dis_limit', 'C4_RT_dis_ramp_up']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (-55.35) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250730 (|objective_diff|=31,559.60)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 218,290.54
  Actual scenario: 186,730.94
  Difference: -31,559.60 (-14.5%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C8_DA_POI_export
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=229.05, mean=45.85
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [12]
      Diagnosis: Maximum dual change is 229.1, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [12]

  [2] C3_RT_ch_limit
      Sensitivity score: 0.692 | Priority: MEDIUM
      Dual change: max=22.99, mean=1.75
      Active-set change: +7 intervals
      Additional binding intervals in predicted scenario: [3, 6, 7, 9, 11, 14, 15, 17, 19, 24, 40]
      Additional binding intervals in actual scenario: [23, 32, 37, 41]
      Diagnosis: The forecast scenario is binding for 7 more intervals than the actual scenario; Additional binding intervals: [3, 6, 7, 9, 11, 14, 15, 17, 19, 24, 40]

  [3] C4_DA_ch_limit
      Sensitivity score: 0.645 | Priority: MEDIUM
      Dual change: max=41.35, mean=4.65
      Active-set change: +3 intervals
      Additional binding intervals in predicted scenario: [7, 9, 10, 22, 23]
      Additional binding intervals in actual scenario: [14, 19]
      Diagnosis: The forecast scenario is binding for 3 more intervals than the actual scenario; Additional binding intervals: [7, 9, 10, 22, 23]

  [4] C3_DA_dis_limit
      Sensitivity score: 0.600 | Priority: MEDIUM
      Dual change: max=60.11, mean=9.87
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [11, 14, 19]
      Additional binding intervals in actual scenario: [10, 12]
      Diagnosis: Maximum dual change is 60.1, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [11, 14, 19]

  [5] C10_RT_POI_import
      Sensitivity score: 0.600 | Priority: MEDIUM
      Dual change: max=0.00, mean=0.00
      Active-set change: +5 intervals
      Additional binding intervals in predicted scenario: [3, 6, 7, 11, 40]
      Diagnosis: The forecast scenario is binding for 5 more intervals than the actual scenario; Additional binding intervals: [3, 6, 7, 11, 40]

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 9.24
    Dominant constraint: C1_DA_PV_balance (contribution 34.4%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 10.00
    Dominant constraint: C1_DA_PV_balance (contribution 43.1%)

  SOC_DA:
    Maximum change: 0.58, mean change: 0.21
    Dominant constraint: C8_DA_POI_export (contribution 43.0%)

  P_PV_DA:
    Maximum change: 32.00, mean change: 4.85
    Dominant constraint: C8_DA_POI_export (contribution 51.1%)

  P_PV2B_DA:
    Maximum change: 27.00, mean change: 2.67
    Dominant constraint: C8_DA_POI_export (contribution 55.8%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C8_DA_POI_export (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.25
    Dominant constraint: C8_DA_POI_export (contribution 40.3%)

  P_dis_RT:
    Maximum change: 50.00, mean change: 9.07
    Dominant constraint: C8_DA_POI_export (contribution 46.9%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 8.45
    Dominant constraint: C1_DA_PV_balance (contribution 46.8%)

  SOC_RT:
    Maximum change: 0.38, mean change: 0.14
    Dominant constraint: C1_DA_PV_balance (contribution 45.0%)

  P_PV_RT:
    Maximum change: 77.98, mean change: 4.41
    Dominant constraint: C1_RT_PV_balance (contribution 40.7%)

  P_PV2B_RT:
    Maximum change: 50.00, mean change: 1.96
    Dominant constraint: C9_RT_POI_export (contribution 57.8%)

  P_curt_RT:
    Maximum change: 77.70, mean change: 1.62
    Dominant constraint: C3_RT_ch_limit (contribution 43.5%)

  u_RT:
    Maximum change: 1.00, mean change: 0.17
    Dominant constraint: C8_DA_POI_export (contribution 50.4%)

[Improvement Suggestions]
  Showing top 85 of 85 suggestions

  🔴 [HIGH] C8_DA_POI_export (sensitivity=0.760)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [12]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 229.1, mean dual change is 45.9, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=-34.28, MAE=71.75
    -> [Relax] Relax the boundary of C8_DA_POI_export moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C8_DA_POI_export in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically underestimated (bias -34.28); introduce an asymmetric margin in C8_DA_POI_export to leave more buffer for underestimation

  🟡 [MEDIUM] C3_RT_ch_limit (sensitivity=0.692)
    Evidence: The forecast scenario is additionally binding for 7 intervals (intervals [3, 6, 7, 9, 11, 14, 15, 17, 19, 24, 40]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=-18.46, MAE=25.94
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically underestimated (bias -18.46); introduce an asymmetric margin in C3_RT_ch_limit to leave more buffer for underestimation

  🟡 [MEDIUM] C4_DA_ch_limit (sensitivity=0.645)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [7, 9, 10, 22, 23]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error

  🟡 [MEDIUM] C3_DA_dis_limit (sensitivity=0.600)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [11, 14, 19]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 60.1, mean dual change is 9.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of C3_DA_dis_limit moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C3_DA_dis_limit in the objective to reduce sensitivity to forecast error

  🟡 [MEDIUM] C10_RT_POI_import (sensitivity=0.600)
    Evidence: The forecast scenario is additionally binding for 5 intervals (intervals [3, 6, 7, 11, 40]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C10_RT_POI_import moderately to leave buffer against forecast error

  🟡 [MEDIUM] C2_RT_dis_limit (sensitivity=0.583)
    Evidence: The actual scenario is additionally binding for 4 intervals (intervals [9, 14, 15, 17, 22, 24, 46, 47]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked

  🟡 [MEDIUM] C9_RT_POI_export (sensitivity=0.568)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [25, 32, 37]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=-18.46, MAE=25.94
    -> [Relax] Relax the boundary of C9_RT_POI_export moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically underestimated (bias -18.46); introduce an asymmetric margin in C9_RT_POI_export to leave more buffer for underestimation

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.477)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [9, 15, 19, 21, 44]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: f_PV_DA, bias=+0.04, MAE=0.04
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error
    -> [Asymmetric constraint] f_PV_DA is systematically overestimated (bias +0.04); introduce an asymmetric margin in C4_RT_dis_ramp_down to leave more buffer for overestimation

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.431)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0, 2, 9, 15]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_down (sensitivity=0.420)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [5, 7, 9, 39]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C5_RT_ch_ramp_down to prevent forecast error from causing the constraint to be overlooked

  🟡 [MEDIUM] C4_RT_dis_ramp_up (sensitivity=0.400)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [8, 13, 16, 24, 46]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 14948.2, mean dual change is 14948.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 14948.2, mean dual change is 14948.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 11753.7, mean dual change is 11753.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 14862.2, mean dual change is 14862.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 14862.2, mean dual change is 14862.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 14862.2, mean dual change is 14862.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 14862.2, mean dual change is 14862.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 14862.2, mean dual change is 14862.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 14862.2, mean dual change is 14862.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 14862.2, mean dual change is 14862.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 14862.2, mean dual change is 14862.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 14862.2, mean dual change is 14862.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 14948.2, mean dual change is 14948.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 14862.2, mean dual change is 14862.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 14862.2, mean dual change is 14862.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 897.7, mean dual change is 897.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 897.7, mean dual change is 897.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 14948.2, mean dual change is 14948.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 14948.2, mean dual change is 14948.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 14948.2, mean dual change is 14948.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 14948.2, mean dual change is 14948.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 14948.2, mean dual change is 14948.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 14948.2, mean dual change is 14948.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 14948.2, mean dual change is 14948.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 4277.3, mean dual change is 4277.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 4277.3, mean dual change is 4277.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 4277.3, mean dual change is 4277.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 4277.3, mean dual change is 4277.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 4277.3, mean dual change is 4277.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 4277.3, mean dual change is 4277.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 3007.8, mean dual change is 3007.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 3007.8, mean dual change is 3007.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 3007.8, mean dual change is 3007.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 3007.8, mean dual change is 3007.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 3007.8, mean dual change is 3007.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 3007.8, mean dual change is 3007.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 4277.3, mean dual change is 4277.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 3007.8, mean dual change is 3007.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 3007.8, mean dual change is 3007.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 3007.8, mean dual change is 3007.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 3007.8, mean dual change is 3007.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 3007.8, mean dual change is 3007.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 3007.8, mean dual change is 3007.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 3007.8, mean dual change is 3007.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 3007.8, mean dual change is 3007.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 3007.8, mean dual change is 3007.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 3007.8, mean dual change is 3007.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 4277.3, mean dual change is 4277.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 4510.0, mean dual change is 4510.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 4510.0, mean dual change is 4510.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 4510.0, mean dual change is 4510.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 4510.0, mean dual change is 4510.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 4510.0, mean dual change is 4510.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 4510.0, mean dual change is 4510.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 4510.0, mean dual change is 4510.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 4510.0, mean dual change is 4510.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 4510.0, mean dual change is 4510.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 4510.0, mean dual change is 4510.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 4277.3, mean dual change is 4277.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 4510.0, mean dual change is 4510.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 4510.0, mean dual change is 4510.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 4510.0, mean dual change is 4510.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 4510.0, mean dual change is 4510.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 4510.0, mean dual change is 4510.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 4510.0, mean dual change is 4510.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 4510.0, mean dual change is 4510.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_47 (sensitivity=0.400)
    Evidence: Maximum dual change is 4510.0, mean dual change is 4510.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_47 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 4277.3, mean dual change is 4277.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 4277.3, mean dual change is 4277.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 4277.3, mean dual change is 4277.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 4277.3, mean dual change is 4277.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 4277.3, mean dual change is 4277.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C1_DA_PV_balance (sensitivity=0.371)
    Evidence: Maximum dual change is 92.7, mean dual change is 60.3, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: f_PV_RT, bias=-0.00, MAE=0.01
    -> [Objective improvement] Introduce a robustness penalty related to C1_DA_PV_balance in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] f_PV_RT is systematically underestimated (bias -0.00); introduce an asymmetric margin in C1_DA_PV_balance to leave more buffer for underestimation

  🟢 [LOW] C9_DA_POI_import (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [7, 9]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C9_DA_POI_import moderately to leave buffer against forecast error

[Overall Diagnosis]
  Highly sensitive constraints: ['C8_DA_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (-34.28) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250723 (|objective_diff|=30,010.86)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 92,537.63
  Actual scenario: 62,526.77
  Difference: -30,010.86 (-32.4%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C4_DA_ch_limit
      Sensitivity score: 1.000 | Priority: HIGH
      Dual change: max=103.06, mean=14.50
      Active-set change: +6 intervals
      Additional binding intervals in predicted scenario: [0, 1, 6, 7, 10, 11, 15]
      Additional binding intervals in actual scenario: [14]
      Diagnosis: Maximum dual change is 103.1, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 6 more intervals than the actual scenario; Additional binding intervals: [0, 1, 6, 7, 10, 11, 15]

  [2] C8_DA_POI_export
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=161.27, mean=18.34
      Active-set change: -1 intervals
      Additional binding intervals in predicted scenario: [12]
      Additional binding intervals in actual scenario: [15, 20]
      Diagnosis: Maximum dual change is 161.3, indicating that forecast error materially changed the marginal value of this constraint; The actual scenario is binding for 1 more intervals than the forecast scenario

  [3] C5_RT_ch_ramp_down
      Sensitivity score: 0.724 | Priority: HIGH
      Dual change: max=30.94, mean=1.07
      Active-set change: +8 intervals
      Additional binding intervals in predicted scenario: [0, 2, 10, 13, 16, 22, 26, 32]
      Diagnosis: The forecast scenario is binding for 8 more intervals than the actual scenario; Additional binding intervals: [0, 2, 10, 13, 16, 22, 26, 32]

  [4] C3_RT_ch_limit
      Sensitivity score: 0.712 | Priority: HIGH
      Dual change: max=27.98, mean=1.85
      Active-set change: +14 intervals
      Additional binding intervals in predicted scenario: [1, 3, 8, 9, 11, 14, 17, 18, 19, 20, 22, 24, 25, 30, 31, 36, 46]
      Additional binding intervals in actual scenario: [4, 7, 38]
      Diagnosis: The forecast scenario is binding for 14 more intervals than the actual scenario; Additional binding intervals: [1, 3, 8, 9, 11, 14, 17, 18, 19, 20, 22, 24, 25, 30, 31, 36, 46]

  [5] C2_RT_dis_limit
      Sensitivity score: 0.671 | Priority: MEDIUM
      Dual change: max=17.66, mean=1.85
      Active-set change: -7 intervals
      Additional binding intervals in predicted scenario: [26, 37, 38, 45]
      Additional binding intervals in actual scenario: [1, 3, 8, 9, 11, 14, 17, 20, 24, 36, 46]
      Diagnosis: The actual scenario is binding for 7 more intervals than the forecast scenario

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 11.42
    Dominant constraint: C1_DA_PV_balance (contribution 33.9%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 10.17
    Dominant constraint: C5_DA_SOC_dyn_0 (contribution 3.4%)

  SOC_DA:
    Maximum change: 0.71, mean change: 0.28
    Dominant constraint: C5_DA_SOC_dyn_0 (contribution 3.3%)

  P_PV_DA:
    Maximum change: 46.51, mean change: 6.14
    Dominant constraint: C1_DA_PV_balance (contribution 24.2%)

  P_PV2B_DA:
    Maximum change: 50.00, mean change: 6.76
    Dominant constraint: C8_DA_POI_export (contribution 25.3%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.25
    Dominant constraint: C1_DA_PV_balance (contribution 28.4%)

  P_dis_RT:
    Maximum change: 50.00, mean change: 8.47
    Dominant constraint: C1_DA_PV_balance (contribution 35.9%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 12.16
    Dominant constraint: C5_DA_SOC_dyn_0 (contribution 3.3%)

  SOC_RT:
    Maximum change: 0.55, mean change: 0.19
    Dominant constraint: C5_DA_SOC_dyn_0 (contribution 3.3%)

  P_PV_RT:
    Maximum change: 104.65, mean change: 10.33
    Dominant constraint: C1_RT_PV_balance (contribution 45.9%)

  P_PV2B_RT:
    Maximum change: 50.00, mean change: 2.73
    Dominant constraint: C1_RT_PV_balance (contribution 70.1%)

  P_curt_RT:
    Maximum change: 106.76, mean change: 7.53
    Dominant constraint: C1_RT_PV_balance (contribution 40.0%)

  u_RT:
    Maximum change: 1.00, mean change: 0.33
    Dominant constraint: C1_DA_PV_balance (contribution 31.2%)

[Improvement Suggestions]
  Showing top 84 of 84 suggestions

  🔴 [HIGH] C4_DA_ch_limit (sensitivity=1.000)
    Evidence: The forecast scenario is additionally binding for 6 intervals (intervals [0, 1, 6, 7, 10, 11, 15]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 103.1, mean dual change is 14.5, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=-52.70, MAE=69.02
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C4_DA_ch_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically underestimated (bias -52.70); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for underestimation

  🔴 [HIGH] C8_DA_POI_export (sensitivity=0.760)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [15, 20]), indicating that forecast error hid the need for this constraint
    Evidence: Maximum dual change is 161.3, mean dual change is 18.3, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=-52.70, MAE=69.02
    -> [Tighten] Add a safety margin to C8_DA_POI_export to prevent forecast error from causing the constraint to be overlooked
    -> [Objective improvement] Introduce a robustness penalty related to C8_DA_POI_export in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically underestimated (bias -52.70); introduce an asymmetric margin in C8_DA_POI_export to leave more buffer for underestimation

  🔴 [HIGH] C5_RT_ch_ramp_down (sensitivity=0.724)
    Evidence: The forecast scenario is additionally binding for 8 intervals (intervals [0, 2, 10, 13, 16, 22, 26, 32]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_DA, bias=-52.70, MAE=69.02
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_DA is systematically underestimated (bias -52.70); introduce an asymmetric margin in C5_RT_ch_ramp_down to leave more buffer for underestimation

  🔴 [HIGH] C3_RT_ch_limit (sensitivity=0.712)
    Evidence: The forecast scenario is additionally binding for 14 intervals (intervals [1, 3, 8, 9, 11, 14, 17, 18, 19, 20, 22, 24, 25, 30, 31, 36, 46]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error

  🟡 [MEDIUM] C2_RT_dis_limit (sensitivity=0.671)
    Evidence: The actual scenario is additionally binding for 7 intervals (intervals [1, 3, 8, 9, 11, 14, 17, 20, 24, 36, 46]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked

  🟡 [MEDIUM] C4_RT_dis_ramp_up (sensitivity=0.662)
    Evidence: The forecast scenario is additionally binding for 5 intervals (intervals [7, 10, 13, 16, 23]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_DA, bias=-52.70, MAE=69.02
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_DA is systematically underestimated (bias -52.70); introduce an asymmetric margin in C4_RT_dis_ramp_up to leave more buffer for underestimation

  🟡 [MEDIUM] C9_RT_POI_export (sensitivity=0.641)
    Evidence: The actual scenario is additionally binding for 4 intervals (intervals [30, 31, 32, 37]), indicating that forecast error hid the need for this constraint
    Evidence: Related forecast error: lambda_RT, bias=-23.21, MAE=26.61
    -> [Tighten] Add a safety margin to C9_RT_POI_export to prevent forecast error from causing the constraint to be overlooked
    -> [Asymmetric constraint] lambda_RT is systematically underestimated (bias -23.21); introduce an asymmetric margin in C9_RT_POI_export to leave more buffer for underestimation

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.633)
    Evidence: The forecast scenario is additionally binding for 9 intervals (intervals [1, 4, 9, 11, 14, 21, 25, 29, 36, 46]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C3_DA_dis_limit (sensitivity=0.621)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [14, 20]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 50.2, mean dual change is 8.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of C3_DA_dis_limit moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C3_DA_dis_limit in the objective to reduce sensitivity to forecast error

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.581)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [11, 14, 19, 24, 46]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C9_DA_POI_import (sensitivity=0.420)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [0, 1, 7]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C9_DA_POI_import moderately to leave buffer against forecast error

  🟢 [LOW] C2_DA_PV_must_offer (sensitivity=0.400)
    Evidence: Maximum dual change is 103.1, mean dual change is 6.0, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=-52.70, MAE=69.02
    -> [Objective improvement] Introduce a robustness penalty related to C2_DA_PV_must_offer in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically underestimated (bias -52.70); introduce an asymmetric margin in C2_DA_PV_must_offer to leave more buffer for underestimation

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 17367.5, mean dual change is 17367.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 17367.5, mean dual change is 17367.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 7688.0, mean dual change is 7688.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 7688.0, mean dual change is 7688.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 8535.5, mean dual change is 8535.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 8535.5, mean dual change is 8535.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 8535.5, mean dual change is 8535.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 8535.5, mean dual change is 8535.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 8535.5, mean dual change is 8535.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 8535.5, mean dual change is 8535.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 8535.5, mean dual change is 8535.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 8535.5, mean dual change is 8535.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 17367.5, mean dual change is 17367.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 8535.5, mean dual change is 8535.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 8535.5, mean dual change is 8535.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 8535.5, mean dual change is 8535.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 8535.5, mean dual change is 8535.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 17367.5, mean dual change is 17367.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 17367.5, mean dual change is 17367.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 17367.5, mean dual change is 17367.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 17367.5, mean dual change is 17367.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 17367.5, mean dual change is 17367.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 17367.5, mean dual change is 17367.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 17367.5, mean dual change is 17367.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 885.5, mean dual change is 885.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 885.5, mean dual change is 885.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 4837.8, mean dual change is 4837.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 4837.8, mean dual change is 4837.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 4837.8, mean dual change is 4837.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 4837.8, mean dual change is 4837.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 4837.8, mean dual change is 4837.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 4837.8, mean dual change is 4837.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 4837.8, mean dual change is 4837.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 4837.8, mean dual change is 4837.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 4837.8, mean dual change is 4837.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 4837.8, mean dual change is 4837.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 3245.3, mean dual change is 3245.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 4837.8, mean dual change is 4837.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 5367.9, mean dual change is 5367.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 5367.9, mean dual change is 5367.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 5367.9, mean dual change is 5367.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 5367.9, mean dual change is 5367.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 5367.9, mean dual change is 5367.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 5367.9, mean dual change is 5367.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 5367.9, mean dual change is 5367.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 5367.9, mean dual change is 5367.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 5367.9, mean dual change is 5367.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 3245.3, mean dual change is 3245.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 5367.9, mean dual change is 5367.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 5367.9, mean dual change is 5367.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 5367.9, mean dual change is 5367.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 5367.9, mean dual change is 5367.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 5367.9, mean dual change is 5367.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 5367.9, mean dual change is 5367.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 5367.9, mean dual change is 5367.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 5367.9, mean dual change is 5367.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 5367.9, mean dual change is 5367.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 5367.9, mean dual change is 5367.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 4837.8, mean dual change is 4837.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 5367.9, mean dual change is 5367.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 5367.9, mean dual change is 5367.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 5367.9, mean dual change is 5367.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 5367.9, mean dual change is 5367.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 5367.9, mean dual change is 5367.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 5367.9, mean dual change is 5367.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 1491.4, mean dual change is 1491.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 4837.8, mean dual change is 4837.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 4837.8, mean dual change is 4837.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 4837.8, mean dual change is 4837.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 4837.8, mean dual change is 4837.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 4837.8, mean dual change is 4837.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C10_RT_POI_import (sensitivity=0.300)

[Overall Diagnosis]
  Highly sensitive constraints: ['C4_DA_ch_limit', 'C8_DA_POI_export', 'C5_RT_ch_ramp_down']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (-52.70) and is the main trigger of constraint sensitivity

[Top 150 Constraint Attribution Report Across Remaining Periods]
  Aggregated from 6 remaining periods; showing top 87 of 87 constraints by average sensitivity.

  [1] C4_DA_ch_limit
    Average sensitivity: 0.865 | Max sensitivity: 0.994 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=68.654, dual_mean=12.053, binding=6.667, slack_max_ratio=50000000.000, slack_mean_ratio=17079042.651
    Priority counts: HIGH=6, MEDIUM=0, LOW=0
    Representative diagnosis: Maximum dual change is 60.0, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 4 more intervals than the actual scenario; Additional binding intervals: [0, 1, 6, 7, 9, 10]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately; High-priority improvement item
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [2] C8_DA_POI_export
    Average sensitivity: 0.745 | Max sensitivity: 0.880 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=182.011, dual_mean=27.100, binding=1.167, slack_max_ratio=25915934.008, slack_mean_ratio=1251301.499
    Priority counts: HIGH=3, MEDIUM=3, LOW=0
    Representative diagnosis: Maximum dual change is 205.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [3] C3_RT_ch_limit
    Average sensitivity: 0.686 | Max sensitivity: 0.734 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=21.425, dual_mean=1.878, binding=9.167, slack_max_ratio=50000000.000, slack_mean_ratio=10999900.941
    Priority counts: HIGH=2, MEDIUM=4, LOW=0
    Representative diagnosis: The forecast scenario is binding for 6 more intervals than the actual scenario; Additional binding intervals: [3, 5, 9, 10, 12, 20, 25, 26, 31]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [4] C2_RT_dis_limit
    Average sensitivity: 0.638 | Max sensitivity: 0.688 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=24.379, dual_mean=2.249, binding=5.167, slack_max_ratio=37478225.000, slack_mean_ratio=1852081.062
    Priority counts: HIGH=0, MEDIUM=6, LOW=0
    Representative diagnosis: The actual scenario is binding for 8 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [5] C5_RT_ch_ramp_up
    Average sensitivity: 0.599 | Max sensitivity: 0.717 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=19.763, dual_mean=1.150, binding=4.500, slack_max_ratio=51883345.588, slack_mean_ratio=4268089.214
    Priority counts: HIGH=1, MEDIUM=5, LOW=0
    Representative diagnosis: The forecast scenario is binding for 5 more intervals than the actual scenario; Additional binding intervals: [0, 3, 7, 12, 14, 20, 23]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [6] C5_RT_ch_ramp_down
    Average sensitivity: 0.595 | Max sensitivity: 0.699 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=11.247, dual_mean=0.595, binding=4.500, slack_max_ratio=43011590.364, slack_mean_ratio=4377433.742
    Priority counts: HIGH=0, MEDIUM=6, LOW=0
    Representative diagnosis: The forecast scenario is binding for 5 more intervals than the actual scenario; Additional binding intervals: [2, 4, 6, 11, 13, 18, 21, 24]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [7] C3_DA_dis_limit
    Average sensitivity: 0.593 | Max sensitivity: 0.678 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=58.289, dual_mean=8.012, binding=1.000, slack_max_ratio=45027625.000, slack_mean_ratio=4570228.264
    Priority counts: HIGH=0, MEDIUM=6, LOW=0
    Representative diagnosis: Maximum dual change is 64.5, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 2 more intervals than the actual scenario; Additional binding intervals: [11, 13, 19]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [8] C4_RT_dis_ramp_down
    Average sensitivity: 0.570 | Max sensitivity: 0.707 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=20.015, dual_mean=0.619, binding=3.667, slack_max_ratio=33277516.667, slack_mean_ratio=2689613.139
    Priority counts: HIGH=1, MEDIUM=4, LOW=1
    Representative diagnosis: The forecast scenario is binding for 8 more intervals than the actual scenario; Additional binding intervals: [3, 5, 7, 12, 14, 20, 23, 46]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [9] C4_RT_dis_ramp_up
    Average sensitivity: 0.567 | Max sensitivity: 0.687 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=19.316, dual_mean=1.052, binding=3.500, slack_max_ratio=35000000.000, slack_mean_ratio=3370815.551
    Priority counts: HIGH=0, MEDIUM=5, LOW=1
    Representative diagnosis: The forecast scenario is binding for 6 more intervals than the actual scenario; Additional binding intervals: [2, 4, 6, 11, 13, 19]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [10] C9_RT_POI_export
    Average sensitivity: 0.559 | Max sensitivity: 0.760 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=29.758, dual_mean=3.879, binding=2.500, slack_max_ratio=9194196.454, slack_mean_ratio=338311.702
    Priority counts: HIGH=1, MEDIUM=5, LOW=0
    Representative diagnosis: The actual scenario is binding for 2 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [11] C9_DA_POI_import
    Average sensitivity: 0.440 | Max sensitivity: 0.480 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=0.000, dual_mean=0.000, binding=2.333, slack_max_ratio=50078000.000, slack_mean_ratio=7158759.296
    Priority counts: HIGH=0, MEDIUM=5, LOW=1
    Representative diagnosis: The forecast scenario is binding for 2 more intervals than the actual scenario; Additional binding intervals: [0, 6, 7]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [12] C10_RT_POI_import
    Average sensitivity: 0.432 | Max sensitivity: 0.600 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=0.546, dual_mean=0.011, binding=2.500, slack_max_ratio=85436359.299, slack_mean_ratio=4628957.853
    Priority counts: HIGH=0, MEDIUM=3, LOW=3
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [13] C5_DA_SOC_dyn_0
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=9873.412, dual_mean=9873.412, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 5735.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [14] C5_DA_SOC_dyn_1
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=9873.412, dual_mean=9873.412, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 5735.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [15] C5_DA_SOC_dyn_10
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=12010.035, dual_mean=12010.035, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 16562.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [16] C5_DA_SOC_dyn_11
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=12140.780, dual_mean=12140.780, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 18549.9, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [17] C5_DA_SOC_dyn_12
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=13020.668, dual_mean=13020.668, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 18549.9, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [18] C5_DA_SOC_dyn_13
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=14262.183, dual_mean=14262.183, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 18549.9, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [19] C5_DA_SOC_dyn_14
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=14262.183, dual_mean=14262.183, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 18549.9, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [20] C5_DA_SOC_dyn_15
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=15549.278, dual_mean=15549.278, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 18549.9, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [21] C5_DA_SOC_dyn_16
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=15549.278, dual_mean=15549.278, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 18549.9, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [22] C5_DA_SOC_dyn_17
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=14996.629, dual_mean=14996.629, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 18549.9, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [23] C5_DA_SOC_dyn_18
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=14996.629, dual_mean=14996.629, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 18549.9, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [24] C5_DA_SOC_dyn_19
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=14996.629, dual_mean=14996.629, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 18549.9, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [25] C5_DA_SOC_dyn_2
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=11677.987, dual_mean=11677.987, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 16562.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [26] C5_DA_SOC_dyn_20
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=12396.531, dual_mean=12396.531, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 9636.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [27] C5_DA_SOC_dyn_21
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=12396.531, dual_mean=12396.531, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 9636.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [28] C5_DA_SOC_dyn_22
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=11020.706, dual_mean=11020.706, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 9636.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [29] C5_DA_SOC_dyn_3
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=11807.540, dual_mean=11807.540, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 16562.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [30] C5_DA_SOC_dyn_4
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=14876.492, dual_mean=14876.492, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 16562.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [31] C5_DA_SOC_dyn_5
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=14876.492, dual_mean=14876.492, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 16562.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [32] C5_DA_SOC_dyn_6
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=14876.492, dual_mean=14876.492, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 16562.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [33] C5_DA_SOC_dyn_7
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=14876.492, dual_mean=14876.492, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 16562.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [34] C5_DA_SOC_dyn_8
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=14403.477, dual_mean=14403.477, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 16562.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [35] C5_DA_SOC_dyn_9
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=13034.531, dual_mean=13034.531, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 16562.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [36] C6_RT_SOC_dyn_0
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=4367.247, dual_mean=4367.247, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 3626.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [37] C6_RT_SOC_dyn_1
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=4367.247, dual_mean=4367.247, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 3626.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [38] C6_RT_SOC_dyn_10
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=4726.834, dual_mean=4726.834, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 3626.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [39] C6_RT_SOC_dyn_11
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=4726.834, dual_mean=4726.834, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 3626.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [40] C6_RT_SOC_dyn_12
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=4726.834, dual_mean=4726.834, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 3626.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [41] C6_RT_SOC_dyn_13
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=4726.834, dual_mean=4726.834, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 3626.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [42] C6_RT_SOC_dyn_14
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=4726.834, dual_mean=4726.834, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 3626.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [43] C6_RT_SOC_dyn_15
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=4726.834, dual_mean=4726.834, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 3626.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [44] C6_RT_SOC_dyn_16
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=4984.637, dual_mean=4984.637, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 3626.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [45] C6_RT_SOC_dyn_17
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=4984.637, dual_mean=4984.637, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 3626.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [46] C6_RT_SOC_dyn_18
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=4912.928, dual_mean=4912.928, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 3626.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [47] C6_RT_SOC_dyn_19
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=4912.928, dual_mean=4912.928, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 3626.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [48] C6_RT_SOC_dyn_2
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=4367.247, dual_mean=4367.247, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 3626.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [49] C6_RT_SOC_dyn_20
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=4912.928, dual_mean=4912.928, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 3626.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [50] C6_RT_SOC_dyn_21
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=4912.928, dual_mean=4912.928, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 3626.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [51] C6_RT_SOC_dyn_22
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=5329.543, dual_mean=5329.543, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 6126.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [52] C6_RT_SOC_dyn_23
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=5081.276, dual_mean=5081.276, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 6126.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [53] C6_RT_SOC_dyn_24
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=5081.276, dual_mean=5081.276, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 6126.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [54] C6_RT_SOC_dyn_25
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=5711.640, dual_mean=5711.640, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 6126.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [55] C6_RT_SOC_dyn_26
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=5711.640, dual_mean=5711.640, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 6126.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [56] C6_RT_SOC_dyn_27
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=5711.640, dual_mean=5711.640, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 6126.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [57] C6_RT_SOC_dyn_28
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=5856.793, dual_mean=5856.793, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 6126.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [58] C6_RT_SOC_dyn_29
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=6069.834, dual_mean=6069.834, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 6126.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [59] C6_RT_SOC_dyn_3
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=4726.834, dual_mean=4726.834, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 3626.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [60] C6_RT_SOC_dyn_30
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=6069.834, dual_mean=6069.834, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 6126.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [61] C6_RT_SOC_dyn_31
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=6614.999, dual_mean=6614.999, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 6126.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [62] C6_RT_SOC_dyn_32
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=6614.999, dual_mean=6614.999, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 6126.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [63] C6_RT_SOC_dyn_33
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=6614.999, dual_mean=6614.999, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 6126.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [64] C6_RT_SOC_dyn_34
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=6614.999, dual_mean=6614.999, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 6126.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [65] C6_RT_SOC_dyn_35
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=6705.387, dual_mean=6705.387, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 6126.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [66] C6_RT_SOC_dyn_36
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=6705.387, dual_mean=6705.387, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 6126.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [67] C6_RT_SOC_dyn_37
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=6705.387, dual_mean=6705.387, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 6126.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [68] C6_RT_SOC_dyn_38
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=6705.387, dual_mean=6705.387, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 6126.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [69] C6_RT_SOC_dyn_39
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=6705.387, dual_mean=6705.387, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 6126.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [70] C6_RT_SOC_dyn_4
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=4726.834, dual_mean=4726.834, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 3626.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [71] C6_RT_SOC_dyn_40
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=6705.387, dual_mean=6705.387, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 6126.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [72] C6_RT_SOC_dyn_5
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=4726.834, dual_mean=4726.834, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 3626.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [73] C6_RT_SOC_dyn_6
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=4726.834, dual_mean=4726.834, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 3626.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [74] C6_RT_SOC_dyn_7
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=4726.834, dual_mean=4726.834, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 3626.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [75] C6_RT_SOC_dyn_8
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=4726.834, dual_mean=4726.834, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 3626.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [76] C6_RT_SOC_dyn_9
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=4726.834, dual_mean=4726.834, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 3626.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [77] C6_RT_SOC_dyn_41
    Average sensitivity: 0.333 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=5471.197, dual_mean=5471.197, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 6126.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [78] C6_RT_SOC_dyn_42
    Average sensitivity: 0.333 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=5471.197, dual_mean=5471.197, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 6126.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [79] C6_RT_SOC_dyn_43
    Average sensitivity: 0.333 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=5471.197, dual_mean=5471.197, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 6126.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [80] C6_RT_SOC_dyn_44
    Average sensitivity: 0.333 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=5479.529, dual_mean=5479.529, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 6126.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [81] C6_RT_SOC_dyn_45
    Average sensitivity: 0.333 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=4042.052, dual_mean=4042.052, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 6126.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [82] C6_RT_SOC_dyn_46
    Average sensitivity: 0.333 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=3028.625, dual_mean=3028.625, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 6126.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [83] C6_RT_SOC_dyn_47
    Average sensitivity: 0.333 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=3028.625, dual_mean=3028.625, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Maximum dual change is 6126.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [84] C1_DA_PV_balance
    Average sensitivity: 0.233 | Max sensitivity: 0.294 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=58.226, dual_mean=43.778, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [85] C2_DA_PV_must_offer
    Average sensitivity: 0.221 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=67.082, dual_mean=14.247, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [86] C5_DA_SOC_dyn_23
    Average sensitivity: 0.200 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=4219.677, dual_mean=4219.677, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

  [87] C1_RT_PV_balance
    Average sensitivity: 0.112 | Max sensitivity: 0.143 | Dominant priority: HIGH
    Covered periods: 6 | Average |objective_diff|: 12,838.16
    Average changes: dual_max=27.985, dual_mean=13.594, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=6
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250724', '20250731', '20250728', '20250721', '20250722']

============================================================
