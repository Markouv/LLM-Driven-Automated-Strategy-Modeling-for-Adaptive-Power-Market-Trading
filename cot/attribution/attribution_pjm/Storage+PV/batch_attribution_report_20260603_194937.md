
============================================================
Batch Attribution Analysis Report
============================================================

[Per-Period Objective Summary] (10 periods)
  20250816: objective_diff=-160,512.88, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_DA
  20250817: objective_diff=-231,702.92, top_constraint=C8_DA_POI_export, worst_forecast=lambda_DA
  20250818: objective_diff=-137,620.03, top_constraint=C3_DA_dis_limit, worst_forecast=lambda_DA
  20250819: objective_diff=-157,620.20, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_DA
  20250820: objective_diff=-62,269.38, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_DA
  20250821: objective_diff=-181,913.44, top_constraint=C3_DA_dis_limit, worst_forecast=lambda_DA
  20250822: objective_diff=-107,530.56, top_constraint=C3_DA_dis_limit, worst_forecast=lambda_DA
  20250823: objective_diff=-119,450.50, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_DA
  20250824: objective_diff=-180,329.04, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_DA
  20250825: objective_diff=-206,591.26, top_constraint=C3_DA_dis_limit, worst_forecast=lambda_DA

[Optimization Model Attribution Across Periods]

============================================================
Batch Attribution Summary
============================================================

[High-Frequency Sensitive Constraints Across Periods] (10 periods)

  C4_DA_ch_limit:
    Frequency: 10/10 (100.0%)
    Average sensitivity: 0.849
    Average dual change: 80.44
    Cumulative active-set change: 74 intervals

  C8_DA_POI_export:
    Frequency: 10/10 (100.0%)
    Average sensitivity: 0.791
    Average dual change: 253.42
    Cumulative active-set change: 18 intervals

  C2_RT_dis_limit:
    Frequency: 10/10 (100.0%)
    Average sensitivity: 0.674
    Average dual change: 24.53
    Cumulative active-set change: 90 intervals

  C4_RT_dis_ramp_up:
    Frequency: 10/10 (100.0%)
    Average sensitivity: 0.662
    Average dual change: 22.97
    Cumulative active-set change: 56 intervals

  C5_RT_ch_ramp_down:
    Frequency: 10/10 (100.0%)
    Average sensitivity: 0.582
    Average dual change: 13.56
    Cumulative active-set change: 42 intervals

[Objective Difference Statistics]
  Mean: -154554.02
  Standard deviation: 49849.00
  Max: -62269.38
  Min: -231702.92

[Batch Forecast Bias Summary]
  lambda_DA: avg_MAE=103.22, avg_RMSE=128.40, avg_MBE=+95.29, normal_ratio=0.50, heavy_tail_ratio=1.00, worst_grade=INVALID
  lambda_RT: avg_MAE=41.02, avg_RMSE=48.43, avg_MBE=+38.21, normal_ratio=1.00, heavy_tail_ratio=1.00, worst_grade=INVALID
  f_PV_DA: avg_MAE=0.06, avg_RMSE=0.09, avg_MBE=+0.06, normal_ratio=0.00, heavy_tail_ratio=1.00, worst_grade=INVALID
  f_PV_RT: avg_MAE=0.01, avg_RMSE=0.02, avg_MBE=+0.01, normal_ratio=0.00, heavy_tail_ratio=1.00, worst_grade=UNRELIABLE

[Pooled Forecast-vs-Actual Statistical Analysis Across All Periods]

[Forecast Error Statistics]
  f_PV_DA: MAE=0.06, bias=+0.06, MAPE=29.1%
  f_PV_RT: MAE=0.01, bias=+0.01, MAPE=5.6%
  lambda_DA: MAE=103.22, bias=+95.29, MAPE=253.1%
  lambda_RT: MAE=41.02, bias=+38.21, MAPE=140.6%

[Forecast-vs-Actual Bias Statistical Analysis]
  Features analyzed: 4
  Worst feature by RMSE: lambda_DA (RMSE=130.69)
  Non-normal features: ['f_PV_DA', 'f_PV_RT', 'lambda_DA', 'lambda_RT']
  Heavy-tail features: ['f_PV_DA', 'f_PV_RT', 'lambda_DA', 'lambda_RT']
  Unreliable features: ['f_PV_DA', 'lambda_DA', 'lambda_RT']
  Showing top 4 of 4 feature bias reports

  [Feature] lambda_DA
    Accuracy: MAE=103.22, RMSE=130.69, MAPE=253.15%, MBE=+95.29, R2=-92.748
    Distribution: std=89.44, skew=+0.94, kurtosis=+1.97, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-24.23, P50=85.31, P95=278.79, heavy_tail=True (extreme_ratio=13.75%)
    Temporal: serial_corr=True, trend=退化 (+69.96)
    Conditional: high_vol_mape=0.00%, calm_mape=253.15%, direction_acc=40.00%
    Usability: INVALID | The forecast is invalid and the arbitrage logic cannot be trusted. | Recommended action: Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.

  [Feature] lambda_RT
    Accuracy: MAE=41.02, RMSE=48.55, MAPE=140.62%, MBE=+38.21, R2=-13.553
    Distribution: std=29.96, skew=+0.22, kurtosis=+0.69, Shapiro-Wilk检验 p=0.0194, normal=False
    Quantiles: P5=-10.11, P50=37.39, P95=88.39, heavy_tail=True (extreme_ratio=21.67%)
    Temporal: serial_corr=False, trend=退化 (+38.90)
    Conditional: high_vol_mape=0.00%, calm_mape=140.62%, direction_acc=40.00%
    Usability: INVALID | The forecast is invalid and the arbitrage logic cannot be trusted. | Recommended action: Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.

  [Feature] f_PV_DA
    Accuracy: MAE=0.06, RMSE=0.09, MAPE=49.88%, MBE=+0.06, R2=0.845
    Distribution: std=0.07, skew=+0.71, kurtosis=-1.22, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=0.00, P50=0.01, P95=0.18, heavy_tail=True (extreme_ratio=23.33%)
    Temporal: serial_corr=True, trend=改善 (-10.24)
    Conditional: high_vol_mape=0.00%, calm_mape=29.10%, direction_acc=93.33%
    Usability: INVALID | The forecast is invalid, so constraint thresholds cannot be built reliably. | Recommended action: Switch to robust or interval-based constraints.

  [Feature] f_PV_RT
    Accuracy: MAE=0.01, RMSE=0.02, MAPE=9.27%, MBE=+0.01, R2=0.994
    Distribution: std=0.02, skew=+1.02, kurtosis=+0.34, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=0.00, P50=0.00, P95=0.04, heavy_tail=True (extreme_ratio=15.21%)
    Temporal: serial_corr=True, trend=稳定 (-1.65)
    Conditional: high_vol_mape=0.00%, calm_mape=5.60%, direction_acc=99.38%
    Usability: RELIABLE | Forecast accuracy satisfies the requirement for a constraint threshold baseline. | Recommended action: Can be used directly to build constraints.

[Batch Summary Rows]

  Period: 20250816
    objective_pred: 215903
    objective_true: 55390.4
    objective_diff: -160513
    objective_diff_pct: -74.34
    n_high_sensitivity_constraints: 4
    n_medium_sensitivity_constraints: 8
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 1
    total_binding_change: 49
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 98.26
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit', 'C8_DA_POI_export', 'C5_RT_ch_ramp_up']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+88.48) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 1
    top1_binding_change: 8
    top1_dual_max_change: 136.369
    top2_constraint: C8_DA_POI_export
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 331.926
    top3_constraint: C5_RT_ch_ramp_up
    top3_sensitivity: 0.7406
    top3_binding_change: 5
    top3_dual_max_change: 35.15

  Period: 20250817
    objective_pred: 298189
    objective_true: 66486.1
    objective_diff: -231703
    objective_diff_pct: -77.7
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 7
    top_sensitive_constraint: C8_DA_POI_export
    top_sensitivity_score: 0.82
    total_binding_change: 40
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 129.47
    overall_diagnosis: Highly sensitive constraints: ['C8_DA_POI_export', 'C9_RT_POI_export', 'C2_RT_dis_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+129.47) and is the main trigger of constraint sensitivity
    top1_constraint: C8_DA_POI_export
    top1_sensitivity: 0.82
    top1_binding_change: 2
    top1_dual_max_change: 334.226
    top2_constraint: C9_RT_POI_export
    top2_sensitivity: 0.810344
    top2_binding_change: 4
    top2_dual_max_change: 67.586
    top3_constraint: C2_RT_dis_limit
    top3_sensitivity: 0.736419
    top3_binding_change: -9
    top3_dual_max_change: 34.1047

  Period: 20250818
    objective_pred: 153131
    objective_true: 15510.6
    objective_diff: -137620
    objective_diff_pct: -89.87
    n_high_sensitivity_constraints: 8
    n_medium_sensitivity_constraints: 2
    top_sensitive_constraint: C3_DA_dis_limit
    top_sensitivity_score: 0.88
    total_binding_change: 80
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 108.74
    overall_diagnosis: Highly sensitive constraints: ['C3_DA_dis_limit', 'C4_DA_ch_limit', 'C8_DA_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+108.74) and is the main trigger of constraint sensitivity
    top1_constraint: C3_DA_dis_limit
    top1_sensitivity: 0.88
    top1_binding_change: -3
    top1_dual_max_change: 200.775
    top2_constraint: C4_DA_ch_limit
    top2_sensitivity: 0.860406
    top2_binding_change: 12
    top2_dual_max_change: 65.1014
    top3_constraint: C8_DA_POI_export
    top3_sensitivity: 0.76
    top3_binding_change: 1
    top3_dual_max_change: 175.84

  Period: 20250819
    objective_pred: 186761
    objective_true: 29140.8
    objective_diff: -157620
    objective_diff_pct: -84.4
    n_high_sensitivity_constraints: 5
    n_medium_sensitivity_constraints: 5
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 1
    total_binding_change: 62
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 107.23
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit', 'C3_DA_dis_limit', 'C8_DA_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+100.52) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 1
    top1_binding_change: 10
    top1_dual_max_change: 123.284
    top2_constraint: C3_DA_dis_limit
    top2_sensitivity: 0.88
    top2_binding_change: -3
    top2_dual_max_change: 184.106
    top3_constraint: C8_DA_POI_export
    top3_sensitivity: 0.88
    top3_binding_change: 3
    top3_dual_max_change: 183.829

  Period: 20250820
    objective_pred: 87885.5
    objective_true: 25616.1
    objective_diff: -62269.4
    objective_diff_pct: -70.85
    n_high_sensitivity_constraints: 4
    n_medium_sensitivity_constraints: 6
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 0.853
    total_binding_change: 85
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 65.56
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit', 'C3_DA_dis_limit', 'C4_RT_dis_ramp_up']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+52.99) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 0.852577
    top1_binding_change: 12
    top1_dual_max_change: 63.1443
    top2_constraint: C3_DA_dis_limit
    top2_sensitivity: 0.74128
    top2_binding_change: -4
    top2_dual_max_change: 50.32
    top3_constraint: C4_RT_dis_ramp_up
    top3_sensitivity: 0.705846
    top3_binding_change: 10
    top3_dual_max_change: 26.4614

  Period: 20250821
    objective_pred: 202321
    objective_true: 20407.2
    objective_diff: -181913
    objective_diff_pct: -89.91
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 6
    top_sensitive_constraint: C3_DA_dis_limit
    top_sensitivity_score: 1
    total_binding_change: 79
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 121.89
    overall_diagnosis: Highly sensitive constraints: ['C3_DA_dis_limit', 'C4_DA_ch_limit', 'C8_DA_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+114.39) and is the main trigger of constraint sensitivity
    top1_constraint: C3_DA_dis_limit
    top1_sensitivity: 1
    top1_binding_change: -7
    top1_dual_max_change: 267.944
    top2_constraint: C4_DA_ch_limit
    top2_sensitivity: 1
    top2_binding_change: 11
    top2_dual_max_change: 131.599
    top3_constraint: C8_DA_POI_export
    top3_sensitivity: 1
    top3_binding_change: 5
    top3_dual_max_change: 163.729

  Period: 20250822
    objective_pred: 154973
    objective_true: 47442.5
    objective_diff: -107531
    objective_diff_pct: -69.39
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 8
    top_sensitive_constraint: C3_DA_dis_limit
    top_sensitivity_score: 0.88
    total_binding_change: 42
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 99.16
    overall_diagnosis: Highly sensitive constraints: ['C3_DA_dis_limit', 'C8_DA_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+76.10) and is the main trigger of constraint sensitivity
    top1_constraint: C3_DA_dis_limit
    top1_sensitivity: 0.88
    top1_binding_change: 3
    top1_dual_max_change: 171.013
    top2_constraint: C8_DA_POI_export
    top2_sensitivity: 0.76
    top2_binding_change: -1
    top2_dual_max_change: 390.849
    top3_constraint: C3_RT_ch_limit
    top3_sensitivity: 0.695626
    top3_binding_change: 11
    top3_dual_max_change: 23.9066

  Period: 20250823
    objective_pred: 160137
    objective_true: 40686.9
    objective_diff: -119450
    objective_diff_pct: -74.59
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 9
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 0.936
    total_binding_change: 61
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 87.96
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit', 'C3_DA_dis_limit', 'C4_RT_dis_ramp_up']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+70.51) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 0.935847
    top1_binding_change: 6
    top1_dual_max_change: 83.9618
    top2_constraint: C3_DA_dis_limit
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 210.358
    top3_constraint: C4_RT_dis_ramp_up
    top3_sensitivity: 0.721449
    top3_binding_change: 5
    top3_dual_max_change: 30.3623

  Period: 20250824
    objective_pred: 212594
    objective_true: 32264.8
    objective_diff: -180329
    objective_diff_pct: -84.82
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 8
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 0.826
    total_binding_change: 46
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 101.31
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit', 'C8_DA_POI_export', 'C3_DA_dis_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+100.40) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 0.825662
    top1_binding_change: 6
    top1_dual_max_change: 56.4154
    top2_constraint: C8_DA_POI_export
    top2_sensitivity: 0.82
    top2_binding_change: 2
    top2_dual_max_change: 226.794
    top3_constraint: C3_DA_dis_limit
    top3_sensitivity: 0.76
    top3_binding_change: 1
    top3_dual_max_change: 135.483

  Period: 20250825
    objective_pred: 249315
    objective_true: 42724.2
    objective_diff: -206591
    objective_diff_pct: -82.86
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 8
    top_sensitive_constraint: C3_DA_dis_limit
    top_sensitivity_score: 0.82
    total_binding_change: 32
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 112.65
    overall_diagnosis: Highly sensitive constraints: ['C3_DA_dis_limit', 'C4_DA_ch_limit', 'C3_RT_ch_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+111.32) and is the main trigger of constraint sensitivity
    top1_constraint: C3_DA_dis_limit
    top1_sensitivity: 0.82
    top1_binding_change: 2
    top1_dual_max_change: 292.879
    top2_constraint: C4_DA_ch_limit
    top2_sensitivity: 0.748894
    top2_binding_change: 5
    top2_dual_max_change: 37.2235
    top3_constraint: C3_RT_ch_limit
    top3_sensitivity: 0.700483
    top3_binding_change: 9
    top3_dual_max_change: 25.1207

[Detailed Attribution Reports for Top 6 Objective-Impact Periods]

------------------------------------------------------------
Detailed Attribution Report for Period 20250817 (|objective_diff|=231,702.92)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 298,189.07
  Actual scenario: 66,486.15
  Difference: -231,702.92 (-77.7%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C8_DA_POI_export
      Sensitivity score: 0.820 | Priority: HIGH
      Dual change: max=334.23, mean=60.28
      Active-set change: +2 intervals
      Additional binding intervals in predicted scenario: [12, 21]
      Diagnosis: Maximum dual change is 334.2, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 2 more intervals than the actual scenario; Additional binding intervals: [12, 21]

  [2] C9_RT_POI_export
      Sensitivity score: 0.810 | Priority: HIGH
      Dual change: max=67.59, mean=6.23
      Active-set change: +4 intervals
      Additional binding intervals in predicted scenario: [36, 37, 38, 40]
      Diagnosis: Maximum dual change is 67.6, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 4 more intervals than the actual scenario; Additional binding intervals: [36, 37, 38, 40]

  [3] C2_RT_dis_limit
      Sensitivity score: 0.736 | Priority: HIGH
      Dual change: max=34.10, mean=2.14
      Active-set change: -9 intervals
      Additional binding intervals in predicted scenario: [22, 30, 42, 45]
      Additional binding intervals in actual scenario: [1, 2, 8, 13, 16, 17, 23, 25, 37, 38, 40, 43, 46]
      Diagnosis: The actual scenario is binding for 9 more intervals than the forecast scenario

  [4] C3_RT_ch_limit
      Sensitivity score: 0.687 | Priority: MEDIUM
      Dual change: max=21.68, mean=2.59
      Active-set change: +9 intervals
      Additional binding intervals in predicted scenario: [1, 2, 4, 5, 6, 8, 16, 17, 19, 38, 39, 40, 41, 46, 47]
      Additional binding intervals in actual scenario: [9, 12, 14, 24, 30, 36]
      Diagnosis: The forecast scenario is binding for 9 more intervals than the actual scenario; Additional binding intervals: [1, 2, 4, 5, 6, 8, 16, 17, 19, 38, 39, 40, 41, 46, 47]

  [5] C4_DA_ch_limit
      Sensitivity score: 0.648 | Priority: MEDIUM
      Dual change: max=41.93, mean=4.66
      Active-set change: +3 intervals
      Additional binding intervals in predicted scenario: [0, 1, 3, 9, 10, 12, 23]
      Additional binding intervals in actual scenario: [14, 15, 19, 22]
      Diagnosis: The forecast scenario is binding for 3 more intervals than the actual scenario; Additional binding intervals: [0, 1, 3, 9, 10, 12, 23]

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 14.80
    Dominant constraint: C1_DA_PV_balance (contribution 56.2%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 7.44
    Dominant constraint: C5_DA_SOC_dyn_23 (contribution 3.6%)

  SOC_DA:
    Maximum change: 0.79, mean change: 0.24
    Dominant constraint: C5_DA_SOC_dyn_23 (contribution 3.5%)

  P_PV_DA:
    Maximum change: 27.00, mean change: 7.34
    Dominant constraint: C8_DA_POI_export (contribution 47.0%)

  P_PV2B_DA:
    Maximum change: 25.42, mean change: 2.65
    Dominant constraint: C8_DA_POI_export (contribution 58.4%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C8_DA_POI_export (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.42
    Dominant constraint: C1_DA_PV_balance (contribution 53.7%)

  P_dis_RT:
    Maximum change: 50.00, mean change: 10.19
    Dominant constraint: C1_DA_PV_balance (contribution 34.3%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 12.22
    Dominant constraint: C5_DA_SOC_dyn_23 (contribution 3.6%)

  SOC_RT:
    Maximum change: 0.43, mean change: 0.14
    Dominant constraint: C5_DA_SOC_dyn_23 (contribution 3.5%)

  P_PV_RT:
    Maximum change: 53.47, mean change: 5.17
    Dominant constraint: C9_RT_POI_export (contribution 43.3%)

  P_PV2B_RT:
    Maximum change: 50.00, mean change: 4.18
    Dominant constraint: C9_RT_POI_export (contribution 42.4%)

  P_curt_RT:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C8_DA_POI_export (contribution 0.0%)

  u_RT:
    Maximum change: 1.00, mean change: 0.29
    Dominant constraint: C1_DA_PV_balance (contribution 35.0%)

[Improvement Suggestions]
  Showing top 85 of 85 suggestions

  🔴 [HIGH] C8_DA_POI_export (sensitivity=0.820)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [12, 21]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 334.2, mean dual change is 60.3, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+129.47, MAE=129.47
    -> [Relax] Relax the boundary of C8_DA_POI_export moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C8_DA_POI_export in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +129.47); introduce an asymmetric margin in C8_DA_POI_export to leave more buffer for overestimation

  🔴 [HIGH] C9_RT_POI_export (sensitivity=0.810)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [36, 37, 38, 40]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 67.6, mean dual change is 6.2, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_RT, bias=+39.77, MAE=43.08
    -> [Relax] Relax the boundary of C9_RT_POI_export moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C9_RT_POI_export in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +39.77); introduce an asymmetric margin in C9_RT_POI_export to leave more buffer for overestimation

  🔴 [HIGH] C2_RT_dis_limit (sensitivity=0.736)
    Evidence: The actual scenario is additionally binding for 9 intervals (intervals [1, 2, 8, 13, 16, 17, 23, 25, 37, 38, 40, 43, 46]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked

  🟡 [MEDIUM] C3_RT_ch_limit (sensitivity=0.687)
    Evidence: The forecast scenario is additionally binding for 9 intervals (intervals [1, 2, 4, 5, 6, 8, 16, 17, 19, 38, 39, 40, 41, 46, 47]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=+39.77, MAE=43.08
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +39.77); introduce an asymmetric margin in C3_RT_ch_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C4_DA_ch_limit (sensitivity=0.648)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [0, 1, 3, 9, 10, 12, 23]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_DA, bias=+129.47, MAE=129.47
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +129.47); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C4_RT_dis_ramp_up (sensitivity=0.635)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [7, 12, 15, 20, 42, 46]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.634)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [8, 13, 17, 22, 45]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_down (sensitivity=0.523)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [0, 7, 12, 20]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C3_DA_dis_limit (sensitivity=0.439)

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.413)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [9, 14, 17]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error

  🟢 [LOW] C1_DA_PV_balance (sensitivity=0.400)
    Evidence: Maximum dual change is 113.4, mean dual change is 69.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C1_DA_PV_balance in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 21630.5, mean dual change is 21630.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 21630.5, mean dual change is 21630.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 16313.7, mean dual change is 16313.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 16313.7, mean dual change is 16313.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 16313.7, mean dual change is 16313.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 13210.8, mean dual change is 13210.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 13210.8, mean dual change is 13210.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 13210.8, mean dual change is 13210.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 13210.8, mean dual change is 13210.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 13210.8, mean dual change is 13210.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 13210.8, mean dual change is 13210.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 13210.8, mean dual change is 13210.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 12344.4, mean dual change is 12344.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 13210.8, mean dual change is 13210.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 13210.8, mean dual change is 13210.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 13210.8, mean dual change is 13210.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 22930.0, mean dual change is 22930.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 12344.4, mean dual change is 12344.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 12344.4, mean dual change is 12344.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 12344.4, mean dual change is 12344.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 12344.4, mean dual change is 12344.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 12344.4, mean dual change is 12344.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 16313.7, mean dual change is 16313.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 16313.7, mean dual change is 16313.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 9669.2, mean dual change is 9669.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 9669.2, mean dual change is 9669.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 6173.6, mean dual change is 6173.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 6173.6, mean dual change is 6173.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 6173.6, mean dual change is 6173.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 6173.6, mean dual change is 6173.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 6173.6, mean dual change is 6173.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 6173.6, mean dual change is 6173.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 6173.6, mean dual change is 6173.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 6173.6, mean dual change is 6173.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 6173.6, mean dual change is 6173.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 6173.6, mean dual change is 6173.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 9669.2, mean dual change is 9669.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 6173.6, mean dual change is 6173.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 4928.4, mean dual change is 4928.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 4928.4, mean dual change is 4928.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 4928.4, mean dual change is 4928.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 4928.4, mean dual change is 4928.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 4928.4, mean dual change is 4928.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 4928.4, mean dual change is 4928.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 4928.4, mean dual change is 4928.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 4928.4, mean dual change is 4928.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 4928.4, mean dual change is 4928.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 6173.6, mean dual change is 6173.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 4928.4, mean dual change is 4928.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 4928.4, mean dual change is 4928.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 4928.4, mean dual change is 4928.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 4928.4, mean dual change is 4928.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 4928.4, mean dual change is 4928.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 4928.4, mean dual change is 4928.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 4928.4, mean dual change is 4928.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 4928.4, mean dual change is 4928.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 4928.4, mean dual change is 4928.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 4928.4, mean dual change is 4928.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 6173.6, mean dual change is 6173.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 4928.4, mean dual change is 4928.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 4928.4, mean dual change is 4928.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 4928.4, mean dual change is 4928.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 4928.4, mean dual change is 4928.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 4928.4, mean dual change is 4928.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 4928.4, mean dual change is 4928.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 12488.5, mean dual change is 12488.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_47 (sensitivity=0.400)
    Evidence: Maximum dual change is 12488.5, mean dual change is 12488.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_47 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 6173.6, mean dual change is 6173.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 6173.6, mean dual change is 6173.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 6173.6, mean dual change is 6173.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 6173.6, mean dual change is 6173.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 6173.6, mean dual change is 6173.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C10_RT_POI_import (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [9, 12, 13, 14]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C10_RT_POI_import to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C9_DA_POI_import (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0, 3]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C9_DA_POI_import moderately to leave buffer against forecast error

[Overall Diagnosis]
  Highly sensitive constraints: ['C8_DA_POI_export', 'C9_RT_POI_export', 'C2_RT_dis_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+129.47) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250825 (|objective_diff|=206,591.26)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 249,315.44
  Actual scenario: 42,724.18
  Difference: -206,591.26 (-82.9%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C3_DA_dis_limit
      Sensitivity score: 0.820 | Priority: HIGH
      Dual change: max=292.88, mean=24.11
      Active-set change: +2 intervals
      Additional binding intervals in predicted scenario: [14, 19, 20, 22]
      Additional binding intervals in actual scenario: [10, 12]
      Diagnosis: Maximum dual change is 292.9, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 2 more intervals than the actual scenario; Additional binding intervals: [14, 19, 20, 22]

  [2] C4_DA_ch_limit
      Sensitivity score: 0.749 | Priority: HIGH
      Dual change: max=37.22, mean=4.13
      Active-set change: +5 intervals
      Additional binding intervals in predicted scenario: [1, 6, 8, 9, 10, 11, 12, 23]
      Additional binding intervals in actual scenario: [14, 19, 20]
      Diagnosis: The forecast scenario is binding for 5 more intervals than the actual scenario; Additional binding intervals: [1, 6, 8, 9, 10, 11, 12, 23]

  [3] C3_RT_ch_limit
      Sensitivity score: 0.700 | Priority: HIGH
      Dual change: max=25.12, mean=2.58
      Active-set change: +9 intervals
      Additional binding intervals in predicted scenario: [6, 9, 15, 22, 31, 33, 35, 45, 46, 47]
      Additional binding intervals in actual scenario: [12]
      Diagnosis: The forecast scenario is binding for 9 more intervals than the actual scenario; Additional binding intervals: [6, 9, 15, 22, 31, 33, 35, 45, 46, 47]

  [4] C8_DA_POI_export
      Sensitivity score: 0.700 | Priority: MEDIUM
      Dual change: max=403.74, mean=57.20
      Active-set change: +0 intervals
      Additional binding intervals in predicted scenario: [12]
      Additional binding intervals in actual scenario: [20]
      Diagnosis: Maximum dual change is 403.7, indicating that forecast error materially changed the marginal value of this constraint

  [5] C2_RT_dis_limit
      Sensitivity score: 0.590 | Priority: MEDIUM
      Dual change: max=42.43, mean=1.84
      Active-set change: -2 intervals
      Additional binding intervals in predicted scenario: [11, 23, 24, 37, 44]
      Additional binding intervals in actual scenario: [6, 9, 21, 22, 42, 43, 45]
      Diagnosis: The actual scenario is binding for 2 more intervals than the forecast scenario

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 15.60
    Dominant constraint: C1_DA_PV_balance (contribution 54.5%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 10.45
    Dominant constraint: C5_DA_SOC_dyn_10 (contribution 2.4%)

  SOC_DA:
    Maximum change: 0.72, mean change: 0.25
    Dominant constraint: C5_DA_SOC_dyn_10 (contribution 2.3%)

  P_PV_DA:
    Maximum change: 27.00, mean change: 5.78
    Dominant constraint: C8_DA_POI_export (contribution 46.6%)

  P_PV2B_DA:
    Maximum change: 27.00, mean change: 4.42
    Dominant constraint: C8_DA_POI_export (contribution 90.7%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C3_DA_dis_limit (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.38
    Dominant constraint: C1_DA_PV_balance (contribution 40.5%)

  P_dis_RT:
    Maximum change: 50.00, mean change: 10.23
    Dominant constraint: C1_DA_PV_balance (contribution 38.8%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 10.67
    Dominant constraint: C1_DA_PV_balance (contribution 47.6%)

  SOC_RT:
    Maximum change: 0.41, mean change: 0.17
    Dominant constraint: C8_DA_POI_export (contribution 37.6%)

  P_PV_RT:
    Maximum change: 100.00, mean change: 5.57
    Dominant constraint: C1_DA_PV_balance (contribution 22.5%)

  P_PV2B_RT:
    Maximum change: 50.00, mean change: 2.15
    Dominant constraint: C1_DA_PV_balance (contribution 34.5%)

  P_curt_RT:
    Maximum change: 101.75, mean change: 2.12
    Dominant constraint: C3_RT_ch_limit (contribution 51.0%)

  u_RT:
    Maximum change: 1.00, mean change: 0.21
    Dominant constraint: C1_DA_PV_balance (contribution 47.4%)

[Improvement Suggestions]
  Showing top 85 of 85 suggestions

  🔴 [HIGH] C3_DA_dis_limit (sensitivity=0.820)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [14, 19, 20, 22]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 292.9, mean dual change is 24.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of C3_DA_dis_limit moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C3_DA_dis_limit in the objective to reduce sensitivity to forecast error

  🔴 [HIGH] C4_DA_ch_limit (sensitivity=0.749)
    Evidence: The forecast scenario is additionally binding for 5 intervals (intervals [1, 6, 8, 9, 10, 11, 12, 23]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error

  🔴 [HIGH] C3_RT_ch_limit (sensitivity=0.700)
    Evidence: The forecast scenario is additionally binding for 9 intervals (intervals [6, 9, 15, 22, 31, 33, 35, 45, 46, 47]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=+36.41, MAE=40.20
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +36.41); introduce an asymmetric margin in C3_RT_ch_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C8_DA_POI_export (sensitivity=0.700)
    Evidence: Maximum dual change is 403.7, mean dual change is 57.2, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+111.32, MAE=112.65
    -> [Objective improvement] Introduce a robustness penalty related to C8_DA_POI_export in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +111.32); introduce an asymmetric margin in C8_DA_POI_export to leave more buffer for overestimation

  🟡 [MEDIUM] C2_RT_dis_limit (sensitivity=0.590)
    Evidence: The actual scenario is additionally binding for 2 intervals (intervals [6, 9, 21, 22, 42, 43, 45]), indicating that forecast error hid the need for this constraint
    Evidence: Related forecast error: lambda_RT, bias=+36.41, MAE=40.20
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +36.41); introduce an asymmetric margin in C2_RT_dis_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C9_RT_POI_export (sensitivity=0.588)
    Evidence: The actual scenario is additionally binding for 3 intervals (intervals [31, 33, 35, 37, 39]), indicating that forecast error hid the need for this constraint
    Evidence: Related forecast error: lambda_RT, bias=+36.41, MAE=40.20
    -> [Tighten] Add a safety margin to C9_RT_POI_export to prevent forecast error from causing the constraint to be overlooked
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +36.41); introduce an asymmetric margin in C9_RT_POI_export to leave more buffer for overestimation

  🟡 [MEDIUM] C10_RT_POI_import (sensitivity=0.480)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [11, 15, 19]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C10_RT_POI_import moderately to leave buffer against forecast error

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.450)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [6, 41, 44]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C4_RT_dis_ramp_up (sensitivity=0.450)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [5, 12, 21, 42, 45]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_down (sensitivity=0.441)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [2, 12, 20, 33, 35, 37]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C9_DA_POI_import (sensitivity=0.420)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [1, 6, 8]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C9_DA_POI_import moderately to leave buffer against forecast error

  🟢 [LOW] C1_DA_PV_balance (sensitivity=0.400)
    Evidence: Maximum dual change is 295.2, mean dual change is 55.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C1_DA_PV_balance in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 10976.6, mean dual change is 10976.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 10976.6, mean dual change is 10976.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 11644.9, mean dual change is 11644.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 11644.9, mean dual change is 11644.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 11644.9, mean dual change is 11644.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 11644.9, mean dual change is 11644.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 419.9, mean dual change is 419.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 419.9, mean dual change is 419.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 419.9, mean dual change is 419.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 419.9, mean dual change is 419.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 419.9, mean dual change is 419.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 419.9, mean dual change is 419.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 10976.6, mean dual change is 10976.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 419.9, mean dual change is 419.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 419.9, mean dual change is 419.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 419.9, mean dual change is 419.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 6368.4, mean dual change is 6368.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 10976.6, mean dual change is 10976.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 10976.6, mean dual change is 10976.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 10976.6, mean dual change is 10976.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 10976.6, mean dual change is 10976.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 11644.9, mean dual change is 11644.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 11644.9, mean dual change is 11644.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 11644.9, mean dual change is 11644.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 8460.5, mean dual change is 8460.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 8460.5, mean dual change is 8460.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 5763.0, mean dual change is 5763.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 5763.0, mean dual change is 5763.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 5763.0, mean dual change is 5763.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 5763.0, mean dual change is 5763.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 5983.1, mean dual change is 5983.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 5983.1, mean dual change is 5983.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 5983.1, mean dual change is 5983.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 5983.1, mean dual change is 5983.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 5983.1, mean dual change is 5983.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 5983.1, mean dual change is 5983.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 8460.5, mean dual change is 8460.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 5983.1, mean dual change is 5983.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 5983.1, mean dual change is 5983.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 5983.1, mean dual change is 5983.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 5983.1, mean dual change is 5983.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 5983.1, mean dual change is 5983.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 5983.1, mean dual change is 5983.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 5983.1, mean dual change is 5983.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 5983.1, mean dual change is 5983.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 5983.1, mean dual change is 5983.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 5983.1, mean dual change is 5983.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 8460.5, mean dual change is 8460.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 5983.1, mean dual change is 5983.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 5983.1, mean dual change is 5983.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 5983.1, mean dual change is 5983.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 5983.1, mean dual change is 5983.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 5983.1, mean dual change is 5983.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 5983.1, mean dual change is 5983.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 5983.1, mean dual change is 5983.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 5983.1, mean dual change is 5983.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 5983.1, mean dual change is 5983.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 5983.1, mean dual change is 5983.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 8460.5, mean dual change is 8460.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 5983.1, mean dual change is 5983.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 5983.1, mean dual change is 5983.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 5983.1, mean dual change is 5983.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 5983.1, mean dual change is 5983.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 5983.1, mean dual change is 5983.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 10745.9, mean dual change is 10745.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 10745.9, mean dual change is 10745.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_47 (sensitivity=0.400)
    Evidence: Maximum dual change is 10745.9, mean dual change is 10745.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_47 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 8460.5, mean dual change is 8460.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 8460.5, mean dual change is 8460.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 7725.7, mean dual change is 7725.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 7725.7, mean dual change is 7725.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 7725.7, mean dual change is 7725.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_RT_ch_ramp_up (sensitivity=0.339)

[Overall Diagnosis]
  Highly sensitive constraints: ['C3_DA_dis_limit', 'C4_DA_ch_limit', 'C3_RT_ch_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+111.32) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250821 (|objective_diff|=181,913.44)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 202,320.69
  Actual scenario: 20,407.25
  Difference: -181,913.44 (-89.9%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C3_DA_dis_limit
      Sensitivity score: 1.000 | Priority: HIGH
      Dual change: max=267.94, mean=19.76
      Active-set change: -7 intervals
      Additional binding intervals in predicted scenario: [17]
      Additional binding intervals in actual scenario: [9, 11, 12, 13, 16, 19, 20, 23]
      Diagnosis: Maximum dual change is 267.9, indicating that forecast error materially changed the marginal value of this constraint; The actual scenario is binding for 7 more intervals than the forecast scenario

  [2] C4_DA_ch_limit
      Sensitivity score: 1.000 | Priority: HIGH
      Dual change: max=131.60, mean=20.24
      Active-set change: +11 intervals
      Additional binding intervals in predicted scenario: [7, 9, 10, 11, 12, 13, 14, 15, 16, 21, 22, 23]
      Additional binding intervals in actual scenario: [2]
      Diagnosis: Maximum dual change is 131.6, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 11 more intervals than the actual scenario; Additional binding intervals: [7, 9, 10, 11, 12, 13, 14, 15, 16, 21, 22, 23]

  [3] C8_DA_POI_export
      Sensitivity score: 1.000 | Priority: HIGH
      Dual change: max=163.73, mean=20.41
      Active-set change: +5 intervals
      Additional binding intervals in predicted scenario: [12, 13, 16, 19, 20]
      Diagnosis: Maximum dual change is 163.7, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 5 more intervals than the actual scenario; Additional binding intervals: [12, 13, 16, 19, 20]

  [4] C2_RT_dis_limit
      Sensitivity score: 0.675 | Priority: MEDIUM
      Dual change: max=18.79, mean=2.75
      Active-set change: -12 intervals
      Additional binding intervals in predicted scenario: [15, 42]
      Additional binding intervals in actual scenario: [1, 11, 14, 17, 18, 19, 27, 28, 30, 35, 38, 40, 43, 45]
      Diagnosis: The actual scenario is binding for 12 more intervals than the forecast scenario

  [5] C3_RT_ch_limit
      Sensitivity score: 0.660 | Priority: MEDIUM
      Dual change: max=14.88, mean=2.02
      Active-set change: +24 intervals
      Additional binding intervals in predicted scenario: [1, 4, 5, 6, 11, 17, 18, 19, 21, 22, 26, 27, 28, 29, 30, 33, 34, 35, 36, 37, 38, 39, 40, 41, 43, 44, 45]
      Additional binding intervals in actual scenario: [0, 9, 15]
      Diagnosis: The forecast scenario is binding for 24 more intervals than the actual scenario; Additional binding intervals: [1, 4, 5, 6, 11, 17, 18, 19, 21, 22, 26, 27, 28, 29, 30, 33, 34, 35, 36, 37, 38, 39, 40, 41, 43, 44, 45]

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 12.13
    Dominant constraint: C1_DA_PV_balance (contribution 61.5%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 13.91
    Dominant constraint: C1_DA_PV_balance (contribution 52.0%)

  SOC_DA:
    Maximum change: 0.46, mean change: 0.19
    Dominant constraint: C1_DA_PV_balance (contribution 50.5%)

  P_PV_DA:
    Maximum change: 27.00, mean change: 8.16
    Dominant constraint: C1_DA_PV_balance (contribution 49.0%)

  P_PV2B_DA:
    Maximum change: 50.00, mean change: 2.08
    Dominant constraint: C4_DA_ch_limit (contribution 68.4%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C3_DA_dis_limit (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.33
    Dominant constraint: C1_DA_PV_balance (contribution 61.6%)

  P_dis_RT:
    Maximum change: 50.00, mean change: 13.34
    Dominant constraint: C1_DA_PV_balance (contribution 38.6%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 14.25
    Dominant constraint: C5_DA_SOC_dyn_21 (contribution 3.8%)

  SOC_RT:
    Maximum change: 0.35, mean change: 0.13
    Dominant constraint: C5_DA_SOC_dyn_21 (contribution 3.7%)

  P_PV_RT:
    Maximum change: 37.75, mean change: 4.72
    Dominant constraint: C1_DA_PV_balance (contribution 34.4%)

  P_PV2B_RT:
    Maximum change: 40.10, mean change: 4.20
    Dominant constraint: C1_DA_PV_balance (contribution 37.9%)

  P_curt_RT:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C3_DA_dis_limit (contribution 0.0%)

  u_RT:
    Maximum change: 1.00, mean change: 0.40
    Dominant constraint: C1_DA_PV_balance (contribution 37.8%)

[Improvement Suggestions]
  Showing top 83 of 83 suggestions

  🔴 [HIGH] C3_DA_dis_limit (sensitivity=1.000)
    Evidence: The actual scenario is additionally binding for 7 intervals (intervals [9, 11, 12, 13, 16, 19, 20, 23]), indicating that forecast error hid the need for this constraint
    Evidence: Maximum dual change is 267.9, mean dual change is 19.8, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+114.39, MAE=121.89
    -> [Tighten] Add a safety margin to C3_DA_dis_limit to prevent forecast error from causing the constraint to be overlooked
    -> [Objective improvement] Introduce a robustness penalty related to C3_DA_dis_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +114.39); introduce an asymmetric margin in C3_DA_dis_limit to leave more buffer for overestimation

  🔴 [HIGH] C4_DA_ch_limit (sensitivity=1.000)
    Evidence: The forecast scenario is additionally binding for 11 intervals (intervals [7, 9, 10, 11, 12, 13, 14, 15, 16, 21, 22, 23]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 131.6, mean dual change is 20.2, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+114.39, MAE=121.89
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C4_DA_ch_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +114.39); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for overestimation

  🔴 [HIGH] C8_DA_POI_export (sensitivity=1.000)
    Evidence: The forecast scenario is additionally binding for 5 intervals (intervals [12, 13, 16, 19, 20]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 163.7, mean dual change is 20.4, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+114.39, MAE=121.89
    -> [Relax] Relax the boundary of C8_DA_POI_export moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C8_DA_POI_export in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +114.39); introduce an asymmetric margin in C8_DA_POI_export to leave more buffer for overestimation

  🟡 [MEDIUM] C2_RT_dis_limit (sensitivity=0.675)
    Evidence: The actual scenario is additionally binding for 12 intervals (intervals [1, 11, 14, 17, 18, 19, 27, 28, 30, 35, 38, 40, 43, 45]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked

  🟡 [MEDIUM] C3_RT_ch_limit (sensitivity=0.660)
    Evidence: The forecast scenario is additionally binding for 24 intervals (intervals [1, 4, 5, 6, 11, 17, 18, 19, 21, 22, 26, 27, 28, 29, 30, 33, 34, 35, 36, 37, 38, 39, 40, 41, 43, 44, 45]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=+44.17, MAE=44.43
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +44.17); introduce an asymmetric margin in C3_RT_ch_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.637)
    Evidence: The forecast scenario is additionally binding for 5 intervals (intervals [3, 9, 14, 19, 25, 32, 38]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_down (sensitivity=0.632)
    Evidence: The forecast scenario is additionally binding for 6 intervals (intervals [0, 6, 10, 15, 22, 26, 34, 39, 42]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C4_RT_dis_ramp_up (sensitivity=0.609)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [10, 12, 17, 27, 35, 42]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.602)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [14, 19, 29, 38, 44]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=+44.17, MAE=44.43
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +44.17); introduce an asymmetric margin in C4_RT_dis_ramp_down to leave more buffer for overestimation

  🟢 [LOW] C1_DA_PV_balance (sensitivity=0.400)
    Evidence: Maximum dual change is 408.7, mean dual change is 100.0, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+114.39, MAE=121.89
    -> [Objective improvement] Introduce a robustness penalty related to C1_DA_PV_balance in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +114.39); introduce an asymmetric margin in C1_DA_PV_balance to leave more buffer for overestimation

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 14614.7, mean dual change is 14614.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 14614.7, mean dual change is 14614.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 17582.8, mean dual change is 17582.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 20483.1, mean dual change is 20483.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 20483.1, mean dual change is 20483.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 20483.1, mean dual change is 20483.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 20483.1, mean dual change is 20483.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 20483.1, mean dual change is 20483.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 28062.5, mean dual change is 28062.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 25952.3, mean dual change is 25952.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 25952.3, mean dual change is 25952.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 25952.3, mean dual change is 25952.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 14614.7, mean dual change is 14614.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 25952.3, mean dual change is 25952.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 34720.1, mean dual change is 34720.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 34720.1, mean dual change is 34720.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 34720.1, mean dual change is 34720.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 14614.7, mean dual change is 14614.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 14614.7, mean dual change is 14614.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 14614.7, mean dual change is 14614.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 14614.7, mean dual change is 14614.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 14614.7, mean dual change is 14614.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 14614.7, mean dual change is 14614.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 17582.8, mean dual change is 17582.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 11588.4, mean dual change is 11588.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 11588.4, mean dual change is 11588.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 9906.6, mean dual change is 9906.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 9906.6, mean dual change is 9906.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 9906.6, mean dual change is 9906.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 9906.6, mean dual change is 9906.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 9906.6, mean dual change is 9906.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 9906.6, mean dual change is 9906.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 10059.1, mean dual change is 10059.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 10059.1, mean dual change is 10059.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 10059.1, mean dual change is 10059.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 10059.1, mean dual change is 10059.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 9906.6, mean dual change is 9906.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 7846.0, mean dual change is 7846.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 7846.0, mean dual change is 7846.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 7846.0, mean dual change is 7846.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 7846.0, mean dual change is 7846.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 7846.0, mean dual change is 7846.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 7846.0, mean dual change is 7846.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 7846.0, mean dual change is 7846.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 7846.0, mean dual change is 7846.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 7846.0, mean dual change is 7846.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 7846.0, mean dual change is 7846.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 9906.6, mean dual change is 9906.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 7846.0, mean dual change is 7846.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 7846.0, mean dual change is 7846.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 7846.0, mean dual change is 7846.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 7846.0, mean dual change is 7846.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 7846.0, mean dual change is 7846.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 7846.0, mean dual change is 7846.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 7846.0, mean dual change is 7846.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 7846.0, mean dual change is 7846.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 7846.0, mean dual change is 7846.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 6082.9, mean dual change is 6082.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 9906.6, mean dual change is 9906.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 6082.9, mean dual change is 6082.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 6082.9, mean dual change is 6082.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 6082.9, mean dual change is 6082.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 12060.7, mean dual change is 12060.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 12060.7, mean dual change is 12060.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 12060.7, mean dual change is 12060.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 9906.6, mean dual change is 9906.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 9906.6, mean dual change is 9906.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 9906.6, mean dual change is 9906.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 9906.6, mean dual change is 9906.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 9906.6, mean dual change is 9906.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C9_RT_POI_export (sensitivity=0.386)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [28]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: f_PV_RT, bias=+0.01, MAE=0.01
    -> [Relax] Relax the boundary of C9_RT_POI_export moderately to leave buffer against forecast error
    -> [Asymmetric constraint] f_PV_RT is systematically overestimated (bias +0.01); introduce an asymmetric margin in C9_RT_POI_export to leave more buffer for overestimation

  🟢 [LOW] C10_RT_POI_import (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [4, 5, 6]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C10_RT_POI_import moderately to leave buffer against forecast error

  🟢 [LOW] C9_DA_POI_import (sensitivity=0.300)

[Overall Diagnosis]
  Highly sensitive constraints: ['C3_DA_dis_limit', 'C4_DA_ch_limit', 'C8_DA_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+114.39) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250824 (|objective_diff|=180,329.04)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 212,593.82
  Actual scenario: 32,264.79
  Difference: -180,329.04 (-84.8%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C4_DA_ch_limit
      Sensitivity score: 0.826 | Priority: HIGH
      Dual change: max=56.42, mean=7.13
      Active-set change: +6 intervals
      Additional binding intervals in predicted scenario: [0, 1, 2, 5, 6, 10, 11, 12, 13, 14, 23]
      Additional binding intervals in actual scenario: [4, 15, 16, 17, 18]
      Diagnosis: Maximum dual change is 56.4, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 6 more intervals than the actual scenario; Additional binding intervals: [0, 1, 2, 5, 6, 10, 11, 12, 13, 14, 23]

  [2] C8_DA_POI_export
      Sensitivity score: 0.820 | Priority: HIGH
      Dual change: max=226.79, mean=28.99
      Active-set change: +2 intervals
      Additional binding intervals in predicted scenario: [13, 15]
      Diagnosis: Maximum dual change is 226.8, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 2 more intervals than the actual scenario; Additional binding intervals: [13, 15]

  [3] C3_DA_dis_limit
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=135.48, mean=13.44
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [15, 16, 17, 18]
      Additional binding intervals in actual scenario: [1, 10, 13]
      Diagnosis: Maximum dual change is 135.5, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [15, 16, 17, 18]

  [4] C9_RT_POI_export
      Sensitivity score: 0.699 | Priority: MEDIUM
      Dual change: max=39.84, mean=1.53
      Active-set change: -4 intervals
      Additional binding intervals in actual scenario: [33, 35, 37, 40]
      Diagnosis: The actual scenario is binding for 4 more intervals than the forecast scenario

  [5] C3_RT_ch_limit
      Sensitivity score: 0.699 | Priority: MEDIUM
      Dual change: max=24.82, mean=2.21
      Active-set change: +16 intervals
      Additional binding intervals in predicted scenario: [1, 4, 6, 7, 12, 14, 15, 16, 20, 21, 22, 23, 25, 26, 27, 29, 32, 34, 43, 45, 46]
      Additional binding intervals in actual scenario: [11, 28, 35, 41, 42]
      Diagnosis: The forecast scenario is binding for 16 more intervals than the actual scenario; Additional binding intervals: [1, 4, 6, 7, 12, 14, 15, 16, 20, 21, 22, 23, 25, 26, 27, 29, 32, 34, 43, 45, 46]

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 14.19
    Dominant constraint: C1_DA_PV_balance (contribution 53.0%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 10.05
    Dominant constraint: C5_DA_SOC_dyn_22 (contribution 3.3%)

  SOC_DA:
    Maximum change: 0.64, mean change: 0.19
    Dominant constraint: C5_DA_SOC_dyn_22 (contribution 3.3%)

  P_PV_DA:
    Maximum change: 27.00, mean change: 6.65
    Dominant constraint: C1_DA_PV_balance (contribution 42.5%)

  P_PV2B_DA:
    Maximum change: 20.60, mean change: 2.19
    Dominant constraint: C8_DA_POI_export (contribution 57.1%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.46
    Dominant constraint: C1_DA_PV_balance (contribution 50.7%)

  P_dis_RT:
    Maximum change: 50.00, mean change: 14.58
    Dominant constraint: C1_DA_PV_balance (contribution 41.5%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 13.25
    Dominant constraint: C5_DA_SOC_dyn_22 (contribution 3.3%)

  SOC_RT:
    Maximum change: 0.65, mean change: 0.24
    Dominant constraint: C5_DA_SOC_dyn_22 (contribution 3.2%)

  P_PV_RT:
    Maximum change: 47.15, mean change: 4.59
    Dominant constraint: C1_RT_PV_balance (contribution 60.1%)

  P_PV2B_RT:
    Maximum change: 50.00, mean change: 3.77
    Dominant constraint: C1_RT_PV_balance (contribution 65.4%)

  P_curt_RT:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  u_RT:
    Maximum change: 1.00, mean change: 0.40
    Dominant constraint: C1_DA_PV_balance (contribution 43.9%)

[Improvement Suggestions]
  Showing top 85 of 85 suggestions

  🔴 [HIGH] C4_DA_ch_limit (sensitivity=0.826)
    Evidence: The forecast scenario is additionally binding for 6 intervals (intervals [0, 1, 2, 5, 6, 10, 11, 12, 13, 14, 23]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 56.4, mean dual change is 7.1, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+100.40, MAE=101.31
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C4_DA_ch_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +100.40); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for overestimation

  🔴 [HIGH] C8_DA_POI_export (sensitivity=0.820)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [13, 15]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 226.8, mean dual change is 29.0, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+100.40, MAE=101.31
    -> [Relax] Relax the boundary of C8_DA_POI_export moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C8_DA_POI_export in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +100.40); introduce an asymmetric margin in C8_DA_POI_export to leave more buffer for overestimation

  🔴 [HIGH] C3_DA_dis_limit (sensitivity=0.760)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [15, 16, 17, 18]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 135.5, mean dual change is 13.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of C3_DA_dis_limit moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C3_DA_dis_limit in the objective to reduce sensitivity to forecast error

  🟡 [MEDIUM] C9_RT_POI_export (sensitivity=0.699)
    Evidence: The actual scenario is additionally binding for 4 intervals (intervals [33, 35, 37, 40]), indicating that forecast error hid the need for this constraint
    Evidence: Related forecast error: lambda_RT, bias=+36.07, MAE=38.59
    -> [Tighten] Add a safety margin to C9_RT_POI_export to prevent forecast error from causing the constraint to be overlooked
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +36.07); introduce an asymmetric margin in C9_RT_POI_export to leave more buffer for overestimation

  🟡 [MEDIUM] C3_RT_ch_limit (sensitivity=0.699)
    Evidence: The forecast scenario is additionally binding for 16 intervals (intervals [1, 4, 6, 7, 12, 14, 15, 16, 20, 21, 22, 23, 25, 26, 27, 29, 32, 34, 43, 45, 46]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=+36.07, MAE=38.59
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +36.07); introduce an asymmetric margin in C3_RT_ch_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C4_RT_dis_ramp_up (sensitivity=0.667)
    Evidence: The forecast scenario is additionally binding for 5 intervals (intervals [8, 11, 17, 19, 37, 42]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C2_RT_dis_limit (sensitivity=0.609)
    Evidence: The actual scenario is additionally binding for 4 intervals (intervals [1, 4, 9, 10, 12, 18, 20, 23, 34, 43]), indicating that forecast error hid the need for this constraint
    Evidence: Related forecast error: lambda_RT, bias=+36.07, MAE=38.59
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +36.07); introduce an asymmetric margin in C2_RT_dis_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C5_RT_ch_ramp_down (sensitivity=0.494)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [0, 3, 7, 17, 19]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.444)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [2, 5, 10, 12, 18]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.440)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [12, 18, 22, 39]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C9_DA_POI_import (sensitivity=0.420)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [0, 2, 6]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C9_DA_POI_import moderately to leave buffer against forecast error

  🟢 [LOW] C1_DA_PV_balance (sensitivity=0.400)
    Evidence: Maximum dual change is 216.8, mean dual change is 72.8, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+100.40, MAE=101.31
    -> [Objective improvement] Introduce a robustness penalty related to C1_DA_PV_balance in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +100.40); introduce an asymmetric margin in C1_DA_PV_balance to leave more buffer for overestimation

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 13598.8, mean dual change is 13598.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 13598.8, mean dual change is 13598.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 16658.0, mean dual change is 16658.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 16658.0, mean dual change is 16658.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 16658.0, mean dual change is 16658.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 16658.0, mean dual change is 16658.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 16658.0, mean dual change is 16658.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 14996.2, mean dual change is 14996.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 14996.2, mean dual change is 14996.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 14996.2, mean dual change is 14996.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 14996.2, mean dual change is 14996.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 14996.2, mean dual change is 14996.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 9874.7, mean dual change is 9874.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 14996.2, mean dual change is 14996.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 14996.2, mean dual change is 14996.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 21695.1, mean dual change is 21695.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 21695.1, mean dual change is 21695.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 9874.7, mean dual change is 9874.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 9874.7, mean dual change is 9874.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 9874.7, mean dual change is 9874.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 9874.7, mean dual change is 9874.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 9874.7, mean dual change is 9874.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 9874.7, mean dual change is 9874.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 9874.7, mean dual change is 9874.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 12570.2, mean dual change is 12570.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 12570.2, mean dual change is 12570.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 9009.2, mean dual change is 9009.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 9009.2, mean dual change is 9009.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 9009.2, mean dual change is 9009.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_47 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_47 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 6337.0, mean dual change is 6337.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C10_RT_POI_import (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [6, 7, 14, 15, 16]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C10_RT_POI_import moderately to leave buffer against forecast error

[Overall Diagnosis]
  Highly sensitive constraints: ['C4_DA_ch_limit', 'C8_DA_POI_export', 'C3_DA_dis_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+100.40) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250816 (|objective_diff|=160,512.88)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 215,903.31
  Actual scenario: 55,390.43
  Difference: -160,512.88 (-74.3%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C4_DA_ch_limit
      Sensitivity score: 1.000 | Priority: HIGH
      Dual change: max=136.37, mean=13.11
      Active-set change: +8 intervals
      Additional binding intervals in predicted scenario: [0, 1, 2, 5, 7, 9, 10, 11, 12, 13, 23]
      Additional binding intervals in actual scenario: [15, 16, 19]
      Diagnosis: Maximum dual change is 136.4, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 8 more intervals than the actual scenario; Additional binding intervals: [0, 1, 2, 5, 7, 9, 10, 11, 12, 13, 23]

  [2] C8_DA_POI_export
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=331.93, mean=39.14
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [13, 21]
      Additional binding intervals in actual scenario: [20]
      Diagnosis: Maximum dual change is 331.9, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [13, 21]

  [3] C5_RT_ch_ramp_up
      Sensitivity score: 0.741 | Priority: HIGH
      Dual change: max=35.15, mean=1.50
      Active-set change: +5 intervals
      Additional binding intervals in predicted scenario: [2, 4, 12, 15, 17, 20]
      Additional binding intervals in actual scenario: [14]
      Diagnosis: The forecast scenario is binding for 5 more intervals than the actual scenario; Additional binding intervals: [2, 4, 12, 15, 17, 20]

  [4] C2_RT_dis_limit
      Sensitivity score: 0.711 | Priority: HIGH
      Dual change: max=27.73, mean=2.53
      Active-set change: -5 intervals
      Additional binding intervals in predicted scenario: [24, 33, 41, 43]
      Additional binding intervals in actual scenario: [1, 12, 14, 15, 22, 25, 42, 44, 47]
      Diagnosis: The actual scenario is binding for 5 more intervals than the forecast scenario

  [5] C4_RT_dis_ramp_up
      Sensitivity score: 0.695 | Priority: MEDIUM
      Dual change: max=23.84, mean=1.35
      Active-set change: +6 intervals
      Additional binding intervals in predicted scenario: [11, 13, 21, 24, 26, 41, 44]
      Additional binding intervals in actual scenario: [25]
      Diagnosis: The forecast scenario is binding for 6 more intervals than the actual scenario; Additional binding intervals: [11, 13, 21, 24, 26, 41, 44]

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 18.98
    Dominant constraint: C1_DA_PV_balance (contribution 50.6%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 21.54
    Dominant constraint: C5_DA_SOC_dyn_23 (contribution 3.1%)

  SOC_DA:
    Maximum change: 0.96, mean change: 0.43
    Dominant constraint: C5_DA_SOC_dyn_23 (contribution 3.1%)

  P_PV_DA:
    Maximum change: 27.00, mean change: 6.89
    Dominant constraint: C1_DA_PV_balance (contribution 30.4%)

  P_PV2B_DA:
    Maximum change: 27.00, mean change: 3.37
    Dominant constraint: C8_DA_POI_export (contribution 66.6%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.50
    Dominant constraint: C1_DA_PV_balance (contribution 44.8%)

  P_dis_RT:
    Maximum change: 50.00, mean change: 10.44
    Dominant constraint: C1_RT_PV_balance (contribution 32.8%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 9.51
    Dominant constraint: C5_DA_SOC_dyn_23 (contribution 3.1%)

  SOC_RT:
    Maximum change: 0.46, mean change: 0.16
    Dominant constraint: C5_DA_SOC_dyn_23 (contribution 3.1%)

  P_PV_RT:
    Maximum change: 48.32, mean change: 3.85
    Dominant constraint: C1_RT_PV_balance (contribution 34.1%)

  P_PV2B_RT:
    Maximum change: 50.00, mean change: 2.34
    Dominant constraint: C1_RT_PV_balance (contribution 26.9%)

  P_curt_RT:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  u_RT:
    Maximum change: 1.00, mean change: 0.27
    Dominant constraint: C1_RT_PV_balance (contribution 28.3%)

[Improvement Suggestions]
  Showing top 85 of 85 suggestions

  🔴 [HIGH] C4_DA_ch_limit (sensitivity=1.000)
    Evidence: The forecast scenario is additionally binding for 8 intervals (intervals [0, 1, 2, 5, 7, 9, 10, 11, 12, 13, 23]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 136.4, mean dual change is 13.1, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+88.48, MAE=98.26
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C4_DA_ch_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +88.48); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for overestimation

  🔴 [HIGH] C8_DA_POI_export (sensitivity=0.760)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [13, 21]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 331.9, mean dual change is 39.1, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+88.48, MAE=98.26
    -> [Relax] Relax the boundary of C8_DA_POI_export moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C8_DA_POI_export in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +88.48); introduce an asymmetric margin in C8_DA_POI_export to leave more buffer for overestimation

  🔴 [HIGH] C5_RT_ch_ramp_up (sensitivity=0.741)
    Evidence: The forecast scenario is additionally binding for 5 intervals (intervals [2, 4, 12, 15, 17, 20]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error

  🔴 [HIGH] C2_RT_dis_limit (sensitivity=0.711)
    Evidence: The actual scenario is additionally binding for 5 intervals (intervals [1, 12, 14, 15, 22, 25, 42, 44, 47]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked

  🟡 [MEDIUM] C4_RT_dis_ramp_up (sensitivity=0.695)
    Evidence: The forecast scenario is additionally binding for 6 intervals (intervals [11, 13, 21, 24, 26, 41, 44]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_down (sensitivity=0.666)
    Evidence: The forecast scenario is additionally binding for 6 intervals (intervals [0, 3, 5, 10, 18, 21, 35]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C3_RT_ch_limit (sensitivity=0.652)
    Evidence: The forecast scenario is additionally binding for 6 intervals (intervals [1, 14, 18, 22, 25, 35, 44, 45, 46, 47]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.622)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [12, 15, 22, 43, 46]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C3_DA_dis_limit (sensitivity=0.594)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [15, 16, 19, 20]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 58.5, mean dual change is 7.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of C3_DA_dis_limit moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C3_DA_dis_limit in the objective to reduce sensitivity to forecast error

  🟡 [MEDIUM] C9_RT_POI_export (sensitivity=0.548)
    Evidence: The actual scenario is additionally binding for 2 intervals (intervals [35, 41]), indicating that forecast error hid the need for this constraint
    Evidence: Related forecast error: f_PV_RT, bias=+0.01, MAE=0.01
    -> [Tighten] Add a safety margin to C9_RT_POI_export to prevent forecast error from causing the constraint to be overlooked
    -> [Asymmetric constraint] f_PV_RT is systematically overestimated (bias +0.01); introduce an asymmetric margin in C9_RT_POI_export to leave more buffer for overestimation

  🟡 [MEDIUM] C10_RT_POI_import (sensitivity=0.480)
    Evidence: The actual scenario is additionally binding for 3 intervals (intervals [11, 12, 13, 15]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C10_RT_POI_import to prevent forecast error from causing the constraint to be overlooked

  🟡 [MEDIUM] C9_DA_POI_import (sensitivity=0.420)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [0, 1, 2, 7, 9]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C9_DA_POI_import moderately to leave buffer against forecast error

  🟢 [LOW] C1_DA_PV_balance (sensitivity=0.400)
    Evidence: Maximum dual change is 134.6, mean dual change is 57.1, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+88.48, MAE=98.26
    -> [Objective improvement] Introduce a robustness penalty related to C1_DA_PV_balance in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +88.48); introduce an asymmetric margin in C1_DA_PV_balance to leave more buffer for overestimation

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 12932.5, mean dual change is 12932.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 12932.5, mean dual change is 12932.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 12932.5, mean dual change is 12932.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 12932.5, mean dual change is 12932.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 12932.5, mean dual change is 12932.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 12932.5, mean dual change is 12932.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 10162.5, mean dual change is 10162.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 9213.6, mean dual change is 9213.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 9213.6, mean dual change is 9213.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 9213.6, mean dual change is 9213.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 9213.6, mean dual change is 9213.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 9213.6, mean dual change is 9213.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 12932.5, mean dual change is 12932.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 9213.6, mean dual change is 9213.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 9213.6, mean dual change is 9213.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 9213.6, mean dual change is 9213.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 19233.4, mean dual change is 19233.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 12932.5, mean dual change is 12932.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 12932.5, mean dual change is 12932.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 12932.5, mean dual change is 12932.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 12932.5, mean dual change is 12932.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 12932.5, mean dual change is 12932.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 12932.5, mean dual change is 12932.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 12932.5, mean dual change is 12932.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 10166.5, mean dual change is 10166.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 10166.5, mean dual change is 10166.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 7109.4, mean dual change is 7109.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 7109.4, mean dual change is 7109.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 7109.4, mean dual change is 7109.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 7109.4, mean dual change is 7109.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 7109.4, mean dual change is 7109.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 7109.4, mean dual change is 7109.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 7109.4, mean dual change is 7109.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 7109.4, mean dual change is 7109.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 7109.4, mean dual change is 7109.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 7109.4, mean dual change is 7109.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 7109.4, mean dual change is 7109.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 7109.4, mean dual change is 7109.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 7109.4, mean dual change is 7109.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 7109.4, mean dual change is 7109.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 7109.4, mean dual change is 7109.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 4628.9, mean dual change is 4628.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 4628.9, mean dual change is 4628.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 4628.9, mean dual change is 4628.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 4628.9, mean dual change is 4628.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 4628.9, mean dual change is 4628.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 4628.9, mean dual change is 4628.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 7109.4, mean dual change is 7109.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 4628.9, mean dual change is 4628.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 4628.9, mean dual change is 4628.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 4628.9, mean dual change is 4628.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 4628.9, mean dual change is 4628.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 4628.9, mean dual change is 4628.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 4628.9, mean dual change is 4628.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 4628.9, mean dual change is 4628.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 4628.9, mean dual change is 4628.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 4628.9, mean dual change is 4628.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 4628.9, mean dual change is 4628.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 7109.4, mean dual change is 7109.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 4628.9, mean dual change is 4628.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 4628.9, mean dual change is 4628.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 4628.9, mean dual change is 4628.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 4628.9, mean dual change is 4628.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 15484.0, mean dual change is 15484.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 15484.0, mean dual change is 15484.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 15484.0, mean dual change is 15484.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_47 (sensitivity=0.400)
    Evidence: Maximum dual change is 15484.0, mean dual change is 15484.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_47 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 7109.4, mean dual change is 7109.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 7109.4, mean dual change is 7109.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 7109.4, mean dual change is 7109.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 7109.4, mean dual change is 7109.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 7109.4, mean dual change is 7109.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

[Overall Diagnosis]
  Highly sensitive constraints: ['C4_DA_ch_limit', 'C8_DA_POI_export', 'C5_RT_ch_ramp_up']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+88.48) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250819 (|objective_diff|=157,620.20)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 186,760.96
  Actual scenario: 29,140.77
  Difference: -157,620.20 (-84.4%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C4_DA_ch_limit
      Sensitivity score: 1.000 | Priority: HIGH
      Dual change: max=123.28, mean=12.62
      Active-set change: +10 intervals
      Additional binding intervals in predicted scenario: [1, 6, 7, 8, 10, 11, 12, 13, 14, 15, 21]
      Additional binding intervals in actual scenario: [2]
      Diagnosis: Maximum dual change is 123.3, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 10 more intervals than the actual scenario; Additional binding intervals: [1, 6, 7, 8, 10, 11, 12, 13, 14, 15, 21]

  [2] C3_DA_dis_limit
      Sensitivity score: 0.880 | Priority: HIGH
      Dual change: max=184.11, mean=17.09
      Active-set change: -3 intervals
      Additional binding intervals in predicted scenario: [17]
      Additional binding intervals in actual scenario: [13, 14, 15, 20]
      Diagnosis: Maximum dual change is 184.1, indicating that forecast error materially changed the marginal value of this constraint; The actual scenario is binding for 3 more intervals than the forecast scenario

  [3] C8_DA_POI_export
      Sensitivity score: 0.880 | Priority: HIGH
      Dual change: max=183.83, mean=23.43
      Active-set change: +3 intervals
      Additional binding intervals in predicted scenario: [14, 15, 16, 20]
      Additional binding intervals in actual scenario: [17]
      Diagnosis: Maximum dual change is 183.8, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 3 more intervals than the actual scenario; Additional binding intervals: [14, 15, 16, 20]

  [4] C4_RT_dis_ramp_up
      Sensitivity score: 0.749 | Priority: HIGH
      Dual change: max=37.28, mean=1.96
      Active-set change: +5 intervals
      Additional binding intervals in predicted scenario: [11, 14, 16, 24, 26, 37, 39, 42]
      Additional binding intervals in actual scenario: [29, 32, 34]
      Diagnosis: The forecast scenario is binding for 5 more intervals than the actual scenario; Additional binding intervals: [11, 14, 16, 24, 26, 37, 39, 42]

  [5] C3_RT_ch_limit
      Sensitivity score: 0.704 | Priority: HIGH
      Dual change: max=26.10, mean=2.18
      Active-set change: +14 intervals
      Additional binding intervals in predicted scenario: [0, 3, 4, 12, 15, 17, 18, 19, 20, 22, 24, 25, 26, 27, 28, 32, 42, 44, 45]
      Additional binding intervals in actual scenario: [5, 6, 7, 9, 46]
      Diagnosis: The forecast scenario is binding for 14 more intervals than the actual scenario; Additional binding intervals: [0, 3, 4, 12, 15, 17, 18, 19, 20, 22, 24, 25, 26, 27, 28, 32, 42, 44, 45]

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 12.61
    Dominant constraint: C1_DA_PV_balance (contribution 55.4%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 14.95
    Dominant constraint: C5_DA_SOC_dyn_21 (contribution 3.4%)

  SOC_DA:
    Maximum change: 0.54, mean change: 0.19
    Dominant constraint: C5_DA_SOC_dyn_21 (contribution 3.4%)

  P_PV_DA:
    Maximum change: 37.25, mean change: 9.02
    Dominant constraint: C1_DA_PV_balance (contribution 43.8%)

  P_PV2B_DA:
    Maximum change: 50.00, mean change: 2.08
    Dominant constraint: C4_DA_ch_limit (contribution 55.6%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.33
    Dominant constraint: C1_DA_PV_balance (contribution 55.1%)

  P_dis_RT:
    Maximum change: 50.00, mean change: 14.73
    Dominant constraint: C1_RT_PV_balance (contribution 29.3%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 14.94
    Dominant constraint: C5_DA_SOC_dyn_21 (contribution 3.4%)

  SOC_RT:
    Maximum change: 0.44, mean change: 0.18
    Dominant constraint: C5_DA_SOC_dyn_21 (contribution 3.4%)

  P_PV_RT:
    Maximum change: 45.55, mean change: 3.83
    Dominant constraint: C1_RT_PV_balance (contribution 35.4%)

  P_PV2B_RT:
    Maximum change: 50.00, mean change: 3.02
    Dominant constraint: C1_RT_PV_balance (contribution 27.0%)

  P_curt_RT:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  u_RT:
    Maximum change: 1.00, mean change: 0.38
    Dominant constraint: C1_DA_PV_balance (contribution 28.6%)

[Improvement Suggestions]
  Showing top 83 of 83 suggestions

  🔴 [HIGH] C4_DA_ch_limit (sensitivity=1.000)
    Evidence: The forecast scenario is additionally binding for 10 intervals (intervals [1, 6, 7, 8, 10, 11, 12, 13, 14, 15, 21]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 123.3, mean dual change is 12.6, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+100.52, MAE=107.23
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C4_DA_ch_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +100.52); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for overestimation

  🔴 [HIGH] C3_DA_dis_limit (sensitivity=0.880)
    Evidence: The actual scenario is additionally binding for 3 intervals (intervals [13, 14, 15, 20]), indicating that forecast error hid the need for this constraint
    Evidence: Maximum dual change is 184.1, mean dual change is 17.1, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_RT, bias=+38.03, MAE=41.53
    -> [Tighten] Add a safety margin to C3_DA_dis_limit to prevent forecast error from causing the constraint to be overlooked
    -> [Objective improvement] Introduce a robustness penalty related to C3_DA_dis_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +38.03); introduce an asymmetric margin in C3_DA_dis_limit to leave more buffer for overestimation

  🔴 [HIGH] C8_DA_POI_export (sensitivity=0.880)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [14, 15, 16, 20]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 183.8, mean dual change is 23.4, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+100.52, MAE=107.23
    -> [Relax] Relax the boundary of C8_DA_POI_export moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C8_DA_POI_export in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +100.52); introduce an asymmetric margin in C8_DA_POI_export to leave more buffer for overestimation

  🔴 [HIGH] C4_RT_dis_ramp_up (sensitivity=0.749)
    Evidence: The forecast scenario is additionally binding for 5 intervals (intervals [11, 14, 16, 24, 26, 37, 39, 42]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: f_PV_DA, bias=+0.05, MAE=0.05
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error
    -> [Asymmetric constraint] f_PV_DA is systematically overestimated (bias +0.05); introduce an asymmetric margin in C4_RT_dis_ramp_up to leave more buffer for overestimation

  🔴 [HIGH] C3_RT_ch_limit (sensitivity=0.704)
    Evidence: The forecast scenario is additionally binding for 14 intervals (intervals [0, 3, 4, 12, 15, 17, 18, 19, 20, 22, 24, 25, 26, 27, 28, 32, 42, 44, 45]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error

  🟡 [MEDIUM] C2_RT_dis_limit (sensitivity=0.695)
    Evidence: The actual scenario is additionally binding for 8 intervals (intervals [12, 15, 17, 19, 20, 25, 27, 28, 32, 40, 42, 44, 45]), indicating that forecast error hid the need for this constraint
    Evidence: Related forecast error: f_PV_DA, bias=+0.05, MAE=0.05
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked
    -> [Asymmetric constraint] f_PV_DA is systematically overestimated (bias +0.05); introduce an asymmetric margin in C2_RT_dis_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.642)
    Evidence: The forecast scenario is additionally binding for 8 intervals (intervals [12, 15, 20, 25, 28, 36, 38, 41, 43, 45]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.626)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [1, 7, 12, 15, 20, 45]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_down (sensitivity=0.623)
    Evidence: The forecast scenario is additionally binding for 6 intervals (intervals [0, 4, 11, 14, 16, 22, 24, 46]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C9_RT_POI_export (sensitivity=0.492)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [28, 32, 33, 34, 35]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=+38.03, MAE=41.53
    -> [Relax] Relax the boundary of C9_RT_POI_export moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +38.03); introduce an asymmetric margin in C9_RT_POI_export to leave more buffer for overestimation

  🟢 [LOW] C1_DA_PV_balance (sensitivity=0.400)
    Evidence: Maximum dual change is 314.1, mean dual change is 83.3, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+100.52, MAE=107.23
    -> [Objective improvement] Introduce a robustness penalty related to C1_DA_PV_balance in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +100.52); introduce an asymmetric margin in C1_DA_PV_balance to leave more buffer for overestimation

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 15510.9, mean dual change is 15510.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 15510.9, mean dual change is 15510.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 17459.7, mean dual change is 17459.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 17459.7, mean dual change is 17459.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 17459.7, mean dual change is 17459.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 17459.7, mean dual change is 17459.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 17459.7, mean dual change is 17459.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 17459.7, mean dual change is 17459.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 14699.9, mean dual change is 14699.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 14699.9, mean dual change is 14699.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 14699.9, mean dual change is 14699.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 14699.9, mean dual change is 14699.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 15510.9, mean dual change is 15510.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 14699.9, mean dual change is 14699.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 23978.5, mean dual change is 23978.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 15510.9, mean dual change is 15510.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 15510.9, mean dual change is 15510.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 15510.9, mean dual change is 15510.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 15510.9, mean dual change is 15510.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 15510.9, mean dual change is 15510.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 17459.7, mean dual change is 17459.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 17459.7, mean dual change is 17459.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 6792.8, mean dual change is 6792.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 6792.8, mean dual change is 6792.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 6792.8, mean dual change is 6792.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 6792.8, mean dual change is 6792.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 6792.8, mean dual change is 6792.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 6792.8, mean dual change is 6792.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 6792.8, mean dual change is 6792.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 8014.4, mean dual change is 8014.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 8014.4, mean dual change is 8014.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 8014.4, mean dual change is 8014.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 8014.4, mean dual change is 8014.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 8014.4, mean dual change is 8014.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 6792.8, mean dual change is 6792.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 8014.4, mean dual change is 8014.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 8014.4, mean dual change is 8014.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 8014.4, mean dual change is 8014.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 8014.4, mean dual change is 8014.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 8014.4, mean dual change is 8014.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 8014.4, mean dual change is 8014.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 8014.4, mean dual change is 8014.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 8340.1, mean dual change is 8340.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 8340.1, mean dual change is 8340.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 6513.4, mean dual change is 6513.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 6792.8, mean dual change is 6792.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 6513.4, mean dual change is 6513.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 6513.4, mean dual change is 6513.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 6513.4, mean dual change is 6513.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 6513.4, mean dual change is 6513.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 6513.4, mean dual change is 6513.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 6513.4, mean dual change is 6513.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 6513.4, mean dual change is 6513.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 6513.4, mean dual change is 6513.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 6513.4, mean dual change is 6513.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 6513.4, mean dual change is 6513.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 6792.8, mean dual change is 6792.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 6513.4, mean dual change is 6513.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 6513.4, mean dual change is 6513.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 6513.4, mean dual change is 6513.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 6513.4, mean dual change is 6513.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 7009.2, mean dual change is 7009.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 7009.2, mean dual change is 7009.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 6863.3, mean dual change is 6863.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_47 (sensitivity=0.400)
    Evidence: Maximum dual change is 6863.3, mean dual change is 6863.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_47 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 6792.8, mean dual change is 6792.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 6792.8, mean dual change is 6792.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 6792.8, mean dual change is 6792.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 6792.8, mean dual change is 6792.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 6792.8, mean dual change is 6792.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C9_DA_POI_import (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [1, 6, 7]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C9_DA_POI_import moderately to leave buffer against forecast error

  🟢 [LOW] C10_RT_POI_import (sensitivity=0.300)

[Overall Diagnosis]
  Highly sensitive constraints: ['C4_DA_ch_limit', 'C3_DA_dis_limit', 'C8_DA_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+100.52) and is the main trigger of constraint sensitivity

[Top 150 Constraint Attribution Report Across Remaining Periods]
  Aggregated from 4 remaining periods; showing top 87 of 87 constraints by average sensitivity.

  [1] C4_DA_ch_limit
    Average sensitivity: 0.818 | Max sensitivity: 0.936 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=69.404, dual_mean=11.993, binding=7.750, slack_max_ratio=50000000.000, slack_mean_ratio=19677299.855
    Priority counts: HIGH=3, MEDIUM=1, LOW=0
    Representative diagnosis: Maximum dual change is 65.1, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 12 more intervals than the actual scenario; Additional binding intervals: [6, 7, 8, 9, 10, 11, 12, 13, 15, 20, 21, 22]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately; High-priority improvement item
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [2] C3_DA_dis_limit
    Average sensitivity: 0.815 | Max sensitivity: 0.880 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=158.116, dual_mean=21.111, binding=2.750, slack_max_ratio=23619164.748, slack_mean_ratio=2787355.420
    Priority counts: HIGH=4, MEDIUM=0, LOW=0
    Representative diagnosis: Maximum dual change is 200.8, indicating that forecast error materially changed the marginal value of this constraint; The actual scenario is binding for 3 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin; High-priority improvement item
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [3] C8_DA_POI_export
    Average sensitivity: 0.731 | Max sensitivity: 0.760 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=222.492, dual_mean=32.538, binding=1.250, slack_max_ratio=38964840.732, slack_mean_ratio=2440538.732
    Priority counts: HIGH=3, MEDIUM=1, LOW=0
    Representative diagnosis: Maximum dual change is 175.8, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [16]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately; High-priority improvement item
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [4] C4_RT_dis_ramp_up
    Average sensitivity: 0.704 | Max sensitivity: 0.735 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=25.902, dual_mean=1.571, binding=7.500, slack_max_ratio=45000000.000, slack_mean_ratio=5319149.180
    Priority counts: HIGH=3, MEDIUM=1, LOW=0
    Representative diagnosis: The forecast scenario is binding for 10 more intervals than the actual scenario; Additional binding intervals: [6, 11, 16, 19, 27, 29, 32, 37, 42, 45]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately; High-priority improvement item
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [5] C3_RT_ch_limit
    Average sensitivity: 0.691 | Max sensitivity: 0.718 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=22.776, dual_mean=2.071, binding=16.500, slack_max_ratio=50000000.000, slack_mean_ratio=18785704.622
    Priority counts: HIGH=1, MEDIUM=3, LOW=0
    Representative diagnosis: The forecast scenario is binding for 17 more intervals than the actual scenario; Additional binding intervals: [3, 7, 10, 12, 14, 16, 17, 18, 22, 24, 28, 29, 30, 31, 33, 34, 43, 46, 47]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [6] C2_RT_dis_limit
    Average sensitivity: 0.681 | Max sensitivity: 0.707 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=20.326, dual_mean=3.454, binding=12.500, slack_max_ratio=34894319.214, slack_mean_ratio=1545766.971
    Priority counts: HIGH=1, MEDIUM=3, LOW=0
    Representative diagnosis: The actual scenario is binding for 15 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [7] C4_RT_dis_ramp_down
    Average sensitivity: 0.632 | Max sensitivity: 0.703 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=15.522, dual_mean=0.685, binding=6.250, slack_max_ratio=30635987.500, slack_mean_ratio=4608806.899
    Priority counts: HIGH=1, MEDIUM=3, LOW=0
    Representative diagnosis: The forecast scenario is binding for 8 more intervals than the actual scenario; Additional binding intervals: [7, 12, 17, 20, 31, 33, 36, 43]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [8] C5_RT_ch_ramp_down
    Average sensitivity: 0.611 | Max sensitivity: 0.647 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=13.970, dual_mean=0.678, binding=4.500, slack_max_ratio=47017385.545, slack_mean_ratio=4783640.234
    Priority counts: HIGH=0, MEDIUM=4, LOW=0
    Representative diagnosis: The forecast scenario is binding for 6 more intervals than the actual scenario; Additional binding intervals: [3, 8, 11, 15, 19, 22, 24, 27, 42, 45]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [9] C5_RT_ch_ramp_up
    Average sensitivity: 0.607 | Max sensitivity: 0.710 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=16.795, dual_mean=0.844, binding=4.000, slack_max_ratio=37946287.500, slack_mean_ratio=3826193.645
    Priority counts: HIGH=1, MEDIUM=3, LOW=0
    Representative diagnosis: The forecast scenario is binding for 5 more intervals than the actual scenario; Additional binding intervals: [0, 7, 10, 13, 18, 20, 26, 41, 43]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [10] C9_RT_POI_export
    Average sensitivity: 0.418 | Max sensitivity: 0.623 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=14.411, dual_mean=2.076, binding=1.000, slack_max_ratio=18113302.610, slack_mean_ratio=569880.481
    Priority counts: HIGH=0, MEDIUM=2, LOW=2
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [11] C9_DA_POI_import
    Average sensitivity: 0.405 | Max sensitivity: 0.420 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=0.000, dual_mean=0.000, binding=1.750, slack_max_ratio=62500000.000, slack_mean_ratio=9029954.423
    Priority counts: HIGH=0, MEDIUM=3, LOW=1
    Representative diagnosis: The forecast scenario is binding for 2 more intervals than the actual scenario; Additional binding intervals: [6, 7, 10]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [12] C1_DA_PV_balance
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=218.725, dual_mean=69.970, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 368.4, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [13] C5_DA_SOC_dyn_0
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=17940.064, dual_mean=17940.064, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 16590.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [14] C5_DA_SOC_dyn_1
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=17940.064, dual_mean=17940.064, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 16590.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [15] C5_DA_SOC_dyn_10
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=15331.589, dual_mean=15331.589, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 14943.4, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [16] C5_DA_SOC_dyn_11
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=15328.613, dual_mean=15328.613, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 14943.4, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [17] C5_DA_SOC_dyn_12
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=17606.808, dual_mean=17606.808, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 18964.4, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [18] C5_DA_SOC_dyn_13
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=16148.242, dual_mean=16148.242, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 18964.4, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [19] C5_DA_SOC_dyn_14
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=16148.242, dual_mean=16148.242, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 18964.4, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [20] C5_DA_SOC_dyn_15
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=16200.964, dual_mean=16200.964, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 22889.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [21] C5_DA_SOC_dyn_16
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=14665.937, dual_mean=14665.937, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 20616.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [22] C5_DA_SOC_dyn_17
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=14665.937, dual_mean=14665.937, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 20616.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [23] C5_DA_SOC_dyn_18
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=14665.937, dual_mean=14665.937, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 20616.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [24] C5_DA_SOC_dyn_19
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=14665.937, dual_mean=14665.937, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 20616.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [25] C5_DA_SOC_dyn_2
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=17940.064, dual_mean=17940.064, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 16590.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [26] C5_DA_SOC_dyn_20
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=15921.608, dual_mean=15921.608, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 30905.1, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [27] C5_DA_SOC_dyn_21
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=14974.004, dual_mean=14974.004, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 27114.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [28] C5_DA_SOC_dyn_22
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=14974.004, dual_mean=14974.004, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 27114.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [29] C5_DA_SOC_dyn_3
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=17200.551, dual_mean=17200.551, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 16590.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [30] C5_DA_SOC_dyn_4
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=16788.827, dual_mean=16788.827, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 14943.4, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [31] C5_DA_SOC_dyn_5
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=16576.497, dual_mean=16576.497, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 14943.4, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [32] C5_DA_SOC_dyn_6
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=16576.497, dual_mean=16576.497, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 14943.4, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [33] C5_DA_SOC_dyn_7
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=15331.589, dual_mean=15331.589, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 14943.4, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [34] C5_DA_SOC_dyn_8
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=15331.589, dual_mean=15331.589, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 14943.4, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [35] C5_DA_SOC_dyn_9
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=15331.589, dual_mean=15331.589, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 14943.4, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [36] C6_RT_SOC_dyn_0
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7899.630, dual_mean=7899.630, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [37] C6_RT_SOC_dyn_1
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7899.630, dual_mean=7899.630, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [38] C6_RT_SOC_dyn_10
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7899.630, dual_mean=7899.630, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [39] C6_RT_SOC_dyn_11
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7899.630, dual_mean=7899.630, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [40] C6_RT_SOC_dyn_12
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7899.630, dual_mean=7899.630, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [41] C6_RT_SOC_dyn_13
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7859.996, dual_mean=7859.996, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [42] C6_RT_SOC_dyn_14
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7849.258, dual_mean=7849.258, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [43] C6_RT_SOC_dyn_15
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7849.258, dual_mean=7849.258, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [44] C6_RT_SOC_dyn_16
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7849.258, dual_mean=7849.258, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [45] C6_RT_SOC_dyn_17
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7480.305, dual_mean=7480.305, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [46] C6_RT_SOC_dyn_18
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7480.305, dual_mean=7480.305, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [47] C6_RT_SOC_dyn_19
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7480.305, dual_mean=7480.305, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [48] C6_RT_SOC_dyn_2
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7899.630, dual_mean=7899.630, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [49] C6_RT_SOC_dyn_20
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7269.928, dual_mean=7269.928, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [50] C6_RT_SOC_dyn_21
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7269.928, dual_mean=7269.928, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [51] C6_RT_SOC_dyn_22
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=6984.130, dual_mean=6984.130, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [52] C6_RT_SOC_dyn_23
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=8891.654, dual_mean=8891.654, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [53] C6_RT_SOC_dyn_24
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=8891.654, dual_mean=8891.654, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [54] C6_RT_SOC_dyn_25
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=8625.135, dual_mean=8625.135, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [55] C6_RT_SOC_dyn_26
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=8625.135, dual_mean=8625.135, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [56] C6_RT_SOC_dyn_27
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=8625.135, dual_mean=8625.135, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [57] C6_RT_SOC_dyn_28
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7868.974, dual_mean=7868.974, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [58] C6_RT_SOC_dyn_29
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7796.516, dual_mean=7796.516, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [59] C6_RT_SOC_dyn_3
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7899.630, dual_mean=7899.630, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [60] C6_RT_SOC_dyn_30
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7796.516, dual_mean=7796.516, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [61] C6_RT_SOC_dyn_31
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7796.516, dual_mean=7796.516, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [62] C6_RT_SOC_dyn_32
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7796.516, dual_mean=7796.516, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [63] C6_RT_SOC_dyn_33
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7796.516, dual_mean=7796.516, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [64] C6_RT_SOC_dyn_34
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7796.516, dual_mean=7796.516, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [65] C6_RT_SOC_dyn_35
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7796.516, dual_mean=7796.516, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [66] C6_RT_SOC_dyn_36
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7796.516, dual_mean=7796.516, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [67] C6_RT_SOC_dyn_37
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7796.516, dual_mean=7796.516, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [68] C6_RT_SOC_dyn_38
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7796.516, dual_mean=7796.516, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [69] C6_RT_SOC_dyn_39
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7796.516, dual_mean=7796.516, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [70] C6_RT_SOC_dyn_4
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7899.630, dual_mean=7899.630, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [71] C6_RT_SOC_dyn_40
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7796.516, dual_mean=7796.516, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [72] C6_RT_SOC_dyn_41
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7796.516, dual_mean=7796.516, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [73] C6_RT_SOC_dyn_42
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=8453.539, dual_mean=8453.539, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 10823.4, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [74] C6_RT_SOC_dyn_43
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=8453.539, dual_mean=8453.539, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 10823.4, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [75] C6_RT_SOC_dyn_44
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7548.349, dual_mean=7548.349, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 9652.1, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [76] C6_RT_SOC_dyn_45
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7167.289, dual_mean=7167.289, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 9652.1, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [77] C6_RT_SOC_dyn_46
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=8479.460, dual_mean=8479.460, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 9652.1, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [78] C6_RT_SOC_dyn_5
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7899.630, dual_mean=7899.630, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [79] C6_RT_SOC_dyn_6
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7899.630, dual_mean=7899.630, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [80] C6_RT_SOC_dyn_7
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7899.630, dual_mean=7899.630, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [81] C6_RT_SOC_dyn_8
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7899.630, dual_mean=7899.630, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [82] C6_RT_SOC_dyn_9
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=7899.630, dual_mean=7899.630, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8195.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [83] C10_RT_POI_import
    Average sensitivity: 0.375 | Max sensitivity: 0.480 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=0.000, dual_mean=0.000, binding=1.250, slack_max_ratio=42017385.545, slack_mean_ratio=1594475.413
    Priority counts: HIGH=0, MEDIUM=1, LOW=3
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [3, 14]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [84] C6_RT_SOC_dyn_47
    Average sensitivity: 0.300 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=6792.996, dual_mean=6792.996, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 9652.1, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [85] C5_DA_SOC_dyn_23
    Average sensitivity: 0.300 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=3865.943, dual_mean=3865.943, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [86] C1_RT_PV_balance
    Average sensitivity: 0.208 | Max sensitivity: 0.224 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=52.002, dual_mean=19.165, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 55.9, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

  [87] C2_DA_PV_must_offer
    Average sensitivity: 0.205 | Max sensitivity: 0.336 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 106,717.62
    Average changes: dual_max=51.182, dual_mean=9.387, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250818', '20250823', '20250822', '20250820']

============================================================
