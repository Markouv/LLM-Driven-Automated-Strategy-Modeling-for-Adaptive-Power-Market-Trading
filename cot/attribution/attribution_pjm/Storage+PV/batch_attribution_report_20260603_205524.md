
============================================================
Batch Attribution Analysis Report
============================================================

[Per-Period Objective Summary] (10 periods)
  20250911: objective_diff=-198,253.88, top_constraint=C8_DA_POI_export, worst_forecast=lambda_DA
  20250912: objective_diff=-123,262.22, top_constraint=C3_DA_dis_limit, worst_forecast=lambda_DA
  20250913: objective_diff=-187,481.24, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_DA
  20250914: objective_diff=-168,214.82, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_DA
  20250915: objective_diff=-229,195.58, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_DA
  20250916: objective_diff=-172,955.47, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_DA
  20250917: objective_diff=-123,136.43, top_constraint=C3_DA_dis_limit, worst_forecast=lambda_DA
  20250918: objective_diff=-94,627.25, top_constraint=C8_DA_POI_export, worst_forecast=lambda_DA
  20250919: objective_diff=-40,733.25, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_DA
  20250920: objective_diff=-52,129.58, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_DA

[Optimization Model Attribution Across Periods]

============================================================
Batch Attribution Summary
============================================================

[High-Frequency Sensitive Constraints Across Periods] (10 periods)

  C8_DA_POI_export:
    Frequency: 10/10 (100.0%)
    Average sensitivity: 0.790
    Average dual change: 246.12
    Cumulative active-set change: 15 intervals

  C4_DA_ch_limit:
    Frequency: 10/10 (100.0%)
    Average sensitivity: 0.876
    Average dual change: 109.61
    Cumulative active-set change: 71 intervals

  C3_RT_ch_limit:
    Frequency: 10/10 (100.0%)
    Average sensitivity: 0.655
    Average dual change: 25.78
    Cumulative active-set change: 86 intervals

  C3_DA_dis_limit:
    Frequency: 10/10 (100.0%)
    Average sensitivity: 0.749
    Average dual change: 120.29
    Cumulative active-set change: 16 intervals

  C2_RT_dis_limit:
    Frequency: 10/10 (100.0%)
    Average sensitivity: 0.613
    Average dual change: 25.69
    Cumulative active-set change: 53 intervals

[Objective Difference Statistics]
  Mean: -138998.97
  Standard deviation: 62958.78
  Max: -40733.25
  Min: -229195.58

[Batch Forecast Bias Summary]
  lambda_DA: avg_MAE=94.48, avg_RMSE=121.84, avg_MBE=+75.07, normal_ratio=0.50, heavy_tail_ratio=0.90, worst_grade=INVALID
  lambda_RT: avg_MAE=34.23, avg_RMSE=41.88, avg_MBE=+21.16, normal_ratio=0.80, heavy_tail_ratio=1.00, worst_grade=INVALID
  f_PV_DA: avg_MAE=0.05, avg_RMSE=0.08, avg_MBE=+0.05, normal_ratio=0.00, heavy_tail_ratio=1.00, worst_grade=INVALID
  f_PV_RT: avg_MAE=0.01, avg_RMSE=0.02, avg_MBE=+0.01, normal_ratio=0.00, heavy_tail_ratio=1.00, worst_grade=RELIABLE

[Pooled Forecast-vs-Actual Statistical Analysis Across All Periods]

[Forecast Error Statistics]
  f_PV_DA: MAE=0.05, bias=+0.05, MAPE=19.3%
  f_PV_RT: MAE=0.01, bias=+0.01, MAPE=2.7%
  lambda_DA: MAE=94.48, bias=+75.07, MAPE=259.6%
  lambda_RT: MAE=34.23, bias=+21.16, MAPE=103.3%

[Forecast-vs-Actual Bias Statistical Analysis]
  Features analyzed: 4
  Worst feature by RMSE: lambda_DA (RMSE=130.09)
  Non-normal features: ['f_PV_DA', 'f_PV_RT', 'lambda_DA']
  Heavy-tail features: ['f_PV_DA', 'f_PV_RT', 'lambda_DA', 'lambda_RT']
  Unreliable features: ['f_PV_DA', 'lambda_DA', 'lambda_RT']
  Showing top 4 of 4 feature bias reports

  [Feature] lambda_DA
    Accuracy: MAE=94.48, RMSE=130.09, MAPE=259.57%, MBE=+75.07, R2=-159.683
    Distribution: std=106.25, skew=+1.22, kurtosis=+3.62, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-58.50, P50=61.30, P95=254.16, heavy_tail=True (extreme_ratio=8.75%)
    Temporal: serial_corr=True, trend=改善 (-142.48)
    Conditional: high_vol_mape=0.00%, calm_mape=259.57%, direction_acc=49.58%
    Usability: INVALID | The forecast is invalid and the arbitrage logic cannot be trusted. | Recommended action: Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.

  [Feature] lambda_RT
    Accuracy: MAE=34.23, RMSE=42.81, MAPE=103.33%, MBE=+21.16, R2=-5.964
    Distribution: std=37.21, skew=-0.09, kurtosis=+0.30, Shapiro-Wilk检验 p=0.6345, normal=True
    Quantiles: P5=-38.69, P50=20.58, P95=82.89, heavy_tail=True (extreme_ratio=8.75%)
    Temporal: serial_corr=True, trend=改善 (-55.78)
    Conditional: high_vol_mape=0.00%, calm_mape=103.33%, direction_acc=50.62%
    Usability: INVALID | The forecast is invalid and the arbitrage logic cannot be trusted. | Recommended action: Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.

  [Feature] f_PV_DA
    Accuracy: MAE=0.05, RMSE=0.08, MAPE=38.55%, MBE=+0.05, R2=0.856
    Distribution: std=0.07, skew=+0.86, kurtosis=-0.62, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=0.00, P50=0.00, P95=0.18, heavy_tail=True (extreme_ratio=17.92%)
    Temporal: serial_corr=True, trend=退化 (+4.24)
    Conditional: high_vol_mape=0.00%, calm_mape=19.27%, direction_acc=96.25%
    Usability: INVALID | The forecast is invalid, so constraint thresholds cannot be built reliably. | Recommended action: Switch to robust or interval-based constraints.

  [Feature] f_PV_RT
    Accuracy: MAE=0.01, RMSE=0.02, MAPE=5.19%, MBE=+0.01, R2=0.995
    Distribution: std=0.01, skew=+1.32, kurtosis=+1.33, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=0.00, P50=0.00, P95=0.04, heavy_tail=True (extreme_ratio=12.92%)
    Temporal: serial_corr=True, trend=稳定 (-0.92)
    Conditional: high_vol_mape=0.00%, calm_mape=2.70%, direction_acc=98.96%
    Usability: RELIABLE | Forecast accuracy satisfies the requirement for a constraint threshold baseline. | Recommended action: Can be used directly to build constraints.

[Batch Summary Rows]

  Period: 20250911
    objective_pred: 226374
    objective_true: 28120
    objective_diff: -198254
    objective_diff_pct: -87.58
    n_high_sensitivity_constraints: 4
    n_medium_sensitivity_constraints: 7
    top_sensitive_constraint: C8_DA_POI_export
    top_sensitivity_score: 0.82
    total_binding_change: 52
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 123.31
    overall_diagnosis: Highly sensitive constraints: ['C8_DA_POI_export', 'C4_RT_dis_ramp_up', 'C4_DA_ch_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+122.59) and is the main trigger of constraint sensitivity
    top1_constraint: C8_DA_POI_export
    top1_sensitivity: 0.82
    top1_binding_change: 2
    top1_dual_max_change: 420.758
    top2_constraint: C4_RT_dis_ramp_up
    top2_sensitivity: 0.755931
    top2_binding_change: 5
    top2_dual_max_change: 38.9827
    top3_constraint: C4_DA_ch_limit
    top3_sensitivity: 0.726897
    top3_binding_change: 3
    top3_dual_max_change: 61.7241

  Period: 20250912
    objective_pred: 152170
    objective_true: 28907.3
    objective_diff: -123262
    objective_diff_pct: -81
    n_high_sensitivity_constraints: 4
    n_medium_sensitivity_constraints: 6
    top_sensitive_constraint: C3_DA_dis_limit
    top_sensitivity_score: 0.82
    total_binding_change: 40
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 93.78
    overall_diagnosis: Highly sensitive constraints: ['C3_DA_dis_limit', 'C4_RT_dis_ramp_up', 'C3_RT_ch_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+83.86) and is the main trigger of constraint sensitivity
    top1_constraint: C3_DA_dis_limit
    top1_sensitivity: 0.82
    top1_binding_change: 2
    top1_dual_max_change: 135.145
    top2_constraint: C4_RT_dis_ramp_up
    top2_sensitivity: 0.762086
    top2_binding_change: 7
    top2_dual_max_change: 40.5216
    top3_constraint: C3_RT_ch_limit
    top3_sensitivity: 0.747384
    top3_binding_change: 9
    top3_dual_max_change: 36.846

  Period: 20250913
    objective_pred: 218729
    objective_true: 31247.7
    objective_diff: -187481
    objective_diff_pct: -85.71
    n_high_sensitivity_constraints: 5
    n_medium_sensitivity_constraints: 6
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 0.877
    total_binding_change: 44
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 110.37
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit', 'C8_DA_POI_export', 'C3_DA_dis_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+109.94) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 0.877089
    top1_binding_change: 8
    top1_dual_max_change: 69.2723
    top2_constraint: C8_DA_POI_export
    top2_sensitivity: 0.82
    top2_binding_change: -2
    top2_dual_max_change: 109.894
    top3_constraint: C3_DA_dis_limit
    top3_sensitivity: 0.76
    top3_binding_change: 1
    top3_dual_max_change: 240.632

  Period: 20250914
    objective_pred: 200155
    objective_true: 31940.6
    objective_diff: -168215
    objective_diff_pct: -84.04
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 9
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 1
    total_binding_change: 44
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 111.07
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit', 'C8_DA_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+105.34) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 1
    top1_binding_change: 7
    top1_dual_max_change: 106.39
    top2_constraint: C8_DA_POI_export
    top2_sensitivity: 0.82
    top2_binding_change: 2
    top2_dual_max_change: 287.234
    top3_constraint: C4_RT_dis_ramp_up
    top3_sensitivity: 0.698886
    top3_binding_change: 6
    top3_dual_max_change: 24.7214

  Period: 20250915
    objective_pred: 267637
    objective_true: 38441.8
    objective_diff: -229196
    objective_diff_pct: -85.64
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 5
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 0.944
    total_binding_change: 17
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 138.2
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit', 'C8_DA_POI_export', 'C3_DA_dis_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+137.80) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 0.943691
    top1_binding_change: 6
    top1_dual_max_change: 85.9227
    top2_constraint: C8_DA_POI_export
    top2_sensitivity: 0.82
    top2_binding_change: 2
    top2_dual_max_change: 307.634
    top3_constraint: C3_DA_dis_limit
    top3_sensitivity: 0.76
    top3_binding_change: -1
    top3_dual_max_change: 111.85

  Period: 20250916
    objective_pred: 190672
    objective_true: 17716.2
    objective_diff: -172955
    objective_diff_pct: -90.71
    n_high_sensitivity_constraints: 4
    n_medium_sensitivity_constraints: 5
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 1
    total_binding_change: 43
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 147.75
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit', 'C3_DA_dis_limit', 'C8_DA_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+132.30) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 1
    top1_binding_change: 8
    top1_dual_max_change: 320.063
    top2_constraint: C3_DA_dis_limit
    top2_sensitivity: 0.94
    top2_binding_change: -4
    top2_dual_max_change: 172.929
    top3_constraint: C8_DA_POI_export
    top3_sensitivity: 0.82
    top3_binding_change: 2
    top3_dual_max_change: 457.173

  Period: 20250917
    objective_pred: 143041
    objective_true: 19905
    objective_diff: -123136
    objective_diff_pct: -86.08
    n_high_sensitivity_constraints: 5
    n_medium_sensitivity_constraints: 5
    top_sensitive_constraint: C3_DA_dis_limit
    top_sensitivity_score: 1
    total_binding_change: 54
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 82.57
    overall_diagnosis: Highly sensitive constraints: ['C3_DA_dis_limit', 'C4_DA_ch_limit', 'C8_DA_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+64.37) and is the main trigger of constraint sensitivity
    top1_constraint: C3_DA_dis_limit
    top1_sensitivity: 1
    top1_binding_change: -5
    top1_dual_max_change: 145.131
    top2_constraint: C4_DA_ch_limit
    top2_sensitivity: 1
    top2_binding_change: 11
    top2_dual_max_change: 118.539
    top3_constraint: C8_DA_POI_export
    top3_sensitivity: 0.82
    top3_binding_change: 2
    top3_dual_max_change: 106.235

  Period: 20250918
    objective_pred: 135239
    objective_true: 40612.1
    objective_diff: -94627.2
    objective_diff_pct: -69.97
    n_high_sensitivity_constraints: 4
    n_medium_sensitivity_constraints: 7
    top_sensitive_constraint: C8_DA_POI_export
    top_sensitivity_score: 0.82
    total_binding_change: 52
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 45.62
    overall_diagnosis: Highly sensitive constraints: ['C8_DA_POI_export', 'C4_DA_ch_limit', 'C3_RT_ch_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+26.42) and is the main trigger of constraint sensitivity
    top1_constraint: C8_DA_POI_export
    top1_sensitivity: 0.82
    top1_binding_change: 2
    top1_dual_max_change: 247.525
    top2_constraint: C4_DA_ch_limit
    top2_sensitivity: 0.777417
    top2_binding_change: 7
    top2_dual_max_change: 44.3543
    top3_constraint: C3_RT_ch_limit
    top3_sensitivity: 0.709083
    top3_binding_change: 12
    top3_dual_max_change: 27.2706

  Period: 20250919
    objective_pred: 81847.4
    objective_true: 41114.1
    objective_diff: -40733.2
    objective_diff_pct: -49.77
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 9
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 0.768
    total_binding_change: 71
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 40.85
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit', 'C8_DA_POI_export', 'C3_RT_ch_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (-20.47) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 0.767706
    top1_binding_change: 9
    top1_dual_max_change: 41.9266
    top2_constraint: C8_DA_POI_export
    top2_sensitivity: 0.76
    top2_binding_change: -1
    top2_dual_max_change: 130.217
    top3_constraint: C3_RT_ch_limit
    top3_sensitivity: 0.729889
    top3_binding_change: 18
    top3_dual_max_change: 32.4723

  Period: 20250920
    objective_pred: 81164.7
    objective_true: 29035.1
    objective_diff: -52129.6
    objective_diff_pct: -64.23
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 8
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 1
    total_binding_change: 40
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 51.28
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit', 'C5_RT_ch_ramp_up', 'C3_DA_dis_limit']; these constraints materially affect decisions under forecast error; lambda_RT has the largest systematic bias (-18.01) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 1
    top1_binding_change: 11
    top1_dual_max_change: 171.01
    top2_constraint: C5_RT_ch_ramp_up
    top2_sensitivity: 0.790965
    top2_binding_change: 5
    top2_dual_max_change: 47.7413
    top3_constraint: C3_DA_dis_limit
    top3_sensitivity: 0.76
    top3_binding_change: -1
    top3_dual_max_change: 110.931

[Detailed Attribution Reports for Top 6 Objective-Impact Periods]

------------------------------------------------------------
Detailed Attribution Report for Period 20250915 (|objective_diff|=229,195.58)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 267,637.33
  Actual scenario: 38,441.76
  Difference: -229,195.58 (-85.6%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C4_DA_ch_limit
      Sensitivity score: 0.944 | Priority: HIGH
      Dual change: max=85.92, mean=14.47
      Active-set change: +6 intervals
      Additional binding intervals in predicted scenario: [0, 1, 6, 8, 9, 12, 13, 14, 22, 23]
      Additional binding intervals in actual scenario: [3, 7, 17, 19]
      Diagnosis: Maximum dual change is 85.9, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 6 more intervals than the actual scenario; Additional binding intervals: [0, 1, 6, 8, 9, 12, 13, 14, 22, 23]

  [2] C8_DA_POI_export
      Sensitivity score: 0.820 | Priority: HIGH
      Dual change: max=307.63, mean=48.67
      Active-set change: +2 intervals
      Additional binding intervals in predicted scenario: [12, 13, 14, 20]
      Additional binding intervals in actual scenario: [15, 19]
      Diagnosis: Maximum dual change is 307.6, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 2 more intervals than the actual scenario; Additional binding intervals: [12, 13, 14, 20]

  [3] C3_DA_dis_limit
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=111.85, mean=11.09
      Active-set change: -1 intervals
      Additional binding intervals in predicted scenario: [15, 17, 19, 21]
      Additional binding intervals in actual scenario: [10, 12, 13, 14, 20]
      Diagnosis: Maximum dual change is 111.9, indicating that forecast error materially changed the marginal value of this constraint; The actual scenario is binding for 1 more intervals than the forecast scenario

  [4] C5_RT_ch_ramp_up
      Sensitivity score: 0.446 | Priority: MEDIUM
      Dual change: max=6.46, mean=0.50
      Active-set change: +2 intervals
      Additional binding intervals in predicted scenario: [3, 16, 21, 42]
      Additional binding intervals in actual scenario: [1, 15]
      Diagnosis: The forecast scenario is binding for 2 more intervals than the actual scenario; Additional binding intervals: [3, 16, 21, 42]

  [5] C3_RT_ch_limit
      Sensitivity score: 0.437 | Priority: MEDIUM
      Dual change: max=19.13, mean=1.94
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [9, 11, 12, 16, 24, 28, 41, 44, 47]
      Additional binding intervals in actual scenario: [2, 3, 17, 21, 26, 27, 32, 43]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [9, 11, 12, 16, 24, 28, 41, 44, 47]

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 19.29
    Dominant constraint: C1_DA_PV_balance (contribution 58.2%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 15.59
    Dominant constraint: C5_DA_SOC_dyn_22 (contribution 3.1%)

  SOC_DA:
    Maximum change: 0.64, mean change: 0.29
    Dominant constraint: C5_DA_SOC_dyn_22 (contribution 3.1%)

  P_PV_DA:
    Maximum change: 27.00, mean change: 8.83
    Dominant constraint: C8_DA_POI_export (contribution 44.5%)

  P_PV2B_DA:
    Maximum change: 50.00, mean change: 2.24
    Dominant constraint: C4_DA_ch_limit (contribution 49.8%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.46
    Dominant constraint: C1_DA_PV_balance (contribution 54.8%)

  P_dis_RT:
    Maximum change: 34.64, mean change: 8.29
    Dominant constraint: C8_DA_POI_export (contribution 39.2%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 7.49
    Dominant constraint: C5_DA_SOC_dyn_22 (contribution 3.1%)

  SOC_RT:
    Maximum change: 0.53, mean change: 0.22
    Dominant constraint: C5_DA_SOC_dyn_22 (contribution 3.0%)

  P_PV_RT:
    Maximum change: 21.08, mean change: 3.04
    Dominant constraint: C1_RT_PV_balance (contribution 41.5%)

  P_PV2B_RT:
    Maximum change: 27.83, mean change: 1.91
    Dominant constraint: C1_DA_PV_balance (contribution 39.0%)

  P_curt_RT:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  u_RT:
    Maximum change: 1.00, mean change: 0.23
    Dominant constraint: C1_DA_PV_balance (contribution 37.4%)

[Improvement Suggestions]
  Showing top 85 of 85 suggestions

  🔴 [HIGH] C4_DA_ch_limit (sensitivity=0.944)
    Evidence: The forecast scenario is additionally binding for 6 intervals (intervals [0, 1, 6, 8, 9, 12, 13, 14, 22, 23]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 85.9, mean dual change is 14.5, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+137.80, MAE=138.20
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C4_DA_ch_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +137.80); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for overestimation

  🔴 [HIGH] C8_DA_POI_export (sensitivity=0.820)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [12, 13, 14, 20]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 307.6, mean dual change is 48.7, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+137.80, MAE=138.20
    -> [Relax] Relax the boundary of C8_DA_POI_export moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C8_DA_POI_export in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +137.80); introduce an asymmetric margin in C8_DA_POI_export to leave more buffer for overestimation

  🔴 [HIGH] C3_DA_dis_limit (sensitivity=0.760)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [10, 12, 13, 14, 20]), indicating that forecast error hid the need for this constraint
    Evidence: Maximum dual change is 111.9, mean dual change is 11.1, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: f_PV_RT, bias=+0.01, MAE=0.01
    -> [Tighten] Add a safety margin to C3_DA_dis_limit to prevent forecast error from causing the constraint to be overlooked
    -> [Objective improvement] Introduce a robustness penalty related to C3_DA_dis_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] f_PV_RT is systematically overestimated (bias +0.01); introduce an asymmetric margin in C3_DA_dis_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.446)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [3, 16, 21, 42]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C3_RT_ch_limit (sensitivity=0.437)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [9, 11, 12, 16, 24, 28, 41, 44, 47]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=+38.75, MAE=39.09
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +38.75); introduce an asymmetric margin in C3_RT_ch_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.430)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [15, 18, 27, 39, 43]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C4_RT_dis_ramp_down to prevent forecast error from causing the constraint to be overlooked

  🟡 [MEDIUM] C9_RT_POI_export (sensitivity=0.419)
    Evidence: Related forecast error: lambda_RT, bias=+38.75, MAE=39.09
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +38.75); introduce an asymmetric margin in C9_RT_POI_export to leave more buffer for overestimation

  🟡 [MEDIUM] C2_RT_dis_limit (sensitivity=0.416)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [13, 15, 17, 26, 27, 32, 40, 43]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C2_RT_dis_limit moderately to leave buffer against forecast error

  🟢 [LOW] C1_DA_PV_balance (sensitivity=0.400)
    Evidence: Maximum dual change is 223.4, mean dual change is 91.2, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: f_PV_RT, bias=+0.01, MAE=0.01
    -> [Objective improvement] Introduce a robustness penalty related to C1_DA_PV_balance in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] f_PV_RT is systematically overestimated (bias +0.01); introduce an asymmetric margin in C1_DA_PV_balance to leave more buffer for overestimation

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 19790.2, mean dual change is 19790.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 19790.2, mean dual change is 19790.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 18560.2, mean dual change is 18560.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 18560.2, mean dual change is 18560.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 18560.2, mean dual change is 18560.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 18560.2, mean dual change is 18560.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 18560.2, mean dual change is 18560.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 18007.0, mean dual change is 18007.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 18007.0, mean dual change is 18007.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 18007.0, mean dual change is 18007.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 18007.0, mean dual change is 18007.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 18007.0, mean dual change is 18007.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 19790.2, mean dual change is 19790.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 18007.0, mean dual change is 18007.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 18007.0, mean dual change is 18007.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 26157.1, mean dual change is 26157.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 26157.1, mean dual change is 26157.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 19790.2, mean dual change is 19790.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 19790.2, mean dual change is 19790.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 19790.2, mean dual change is 19790.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 19790.2, mean dual change is 19790.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 18560.2, mean dual change is 18560.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 18560.2, mean dual change is 18560.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 18560.2, mean dual change is 18560.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 8908.7, mean dual change is 8908.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 8908.7, mean dual change is 8908.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 8908.7, mean dual change is 8908.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 8908.7, mean dual change is 8908.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 8908.7, mean dual change is 8908.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 7765.5, mean dual change is 7765.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 7765.5, mean dual change is 7765.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 7765.5, mean dual change is 7765.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 7765.5, mean dual change is 7765.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 7765.5, mean dual change is 7765.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 7765.5, mean dual change is 7765.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 7765.5, mean dual change is 7765.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 8908.7, mean dual change is 8908.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 7765.5, mean dual change is 7765.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 7765.5, mean dual change is 7765.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 7765.5, mean dual change is 7765.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 7765.5, mean dual change is 7765.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 7765.5, mean dual change is 7765.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 7765.5, mean dual change is 7765.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 7741.6, mean dual change is 7741.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 7741.6, mean dual change is 7741.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 7741.6, mean dual change is 7741.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 7741.6, mean dual change is 7741.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 8908.7, mean dual change is 8908.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 7741.6, mean dual change is 7741.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 7741.6, mean dual change is 7741.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 7741.6, mean dual change is 7741.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 7741.6, mean dual change is 7741.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 7741.6, mean dual change is 7741.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 7741.6, mean dual change is 7741.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 7741.6, mean dual change is 7741.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 7741.6, mean dual change is 7741.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 7741.6, mean dual change is 7741.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 7741.6, mean dual change is 7741.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 8908.7, mean dual change is 8908.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 7741.6, mean dual change is 7741.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 7741.6, mean dual change is 7741.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 2724.8, mean dual change is 2724.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 2724.8, mean dual change is 2724.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 10063.6, mean dual change is 10063.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 10063.6, mean dual change is 10063.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 10063.6, mean dual change is 10063.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_47 (sensitivity=0.400)
    Evidence: Maximum dual change is 10063.6, mean dual change is 10063.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_47 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 8908.7, mean dual change is 8908.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 8908.7, mean dual change is 8908.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 8908.7, mean dual change is 8908.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 8908.7, mean dual change is 8908.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 8908.7, mean dual change is 8908.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_RT_ch_ramp_down (sensitivity=0.391)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [17, 24, 43]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error

  🟢 [LOW] C10_RT_POI_import (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [2, 3]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C10_RT_POI_import to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C9_DA_POI_import (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0, 1, 8, 9]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C9_DA_POI_import moderately to leave buffer against forecast error

  🟢 [LOW] C4_RT_dis_ramp_up (sensitivity=0.348)

[Overall Diagnosis]
  Highly sensitive constraints: ['C4_DA_ch_limit', 'C8_DA_POI_export', 'C3_DA_dis_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+137.80) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250911 (|objective_diff|=198,253.88)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 226,373.88
  Actual scenario: 28,120.00
  Difference: -198,253.88 (-87.6%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C8_DA_POI_export
      Sensitivity score: 0.820 | Priority: HIGH
      Dual change: max=420.76, mean=51.57
      Active-set change: +2 intervals
      Additional binding intervals in predicted scenario: [14, 15]
      Diagnosis: Maximum dual change is 420.8, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 2 more intervals than the actual scenario; Additional binding intervals: [14, 15]

  [2] C4_RT_dis_ramp_up
      Sensitivity score: 0.756 | Priority: HIGH
      Dual change: max=38.98, mean=1.39
      Active-set change: +5 intervals
      Additional binding intervals in predicted scenario: [4, 17, 23, 27, 36, 44]
      Additional binding intervals in actual scenario: [34]
      Diagnosis: The forecast scenario is binding for 5 more intervals than the actual scenario; Additional binding intervals: [4, 17, 23, 27, 36, 44]

  [3] C4_DA_ch_limit
      Sensitivity score: 0.727 | Priority: HIGH
      Dual change: max=61.72, mean=7.97
      Active-set change: +3 intervals
      Additional binding intervals in predicted scenario: [5, 8, 9, 10, 13, 14, 15, 22]
      Additional binding intervals in actual scenario: [1, 2, 3, 4, 16]
      Diagnosis: Maximum dual change is 61.7, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 3 more intervals than the actual scenario; Additional binding intervals: [5, 8, 9, 10, 13, 14, 15, 22]

  [4] C3_RT_ch_limit
      Sensitivity score: 0.705 | Priority: HIGH
      Dual change: max=26.31, mean=3.01
      Active-set change: +17 intervals
      Additional binding intervals in predicted scenario: [0, 1, 3, 5, 8, 12, 15, 18, 20, 24, 25, 26, 28, 29, 31, 32, 33, 34, 45, 46]
      Additional binding intervals in actual scenario: [6, 9, 44]
      Diagnosis: The forecast scenario is binding for 17 more intervals than the actual scenario; Additional binding intervals: [0, 1, 3, 5, 8, 12, 15, 18, 20, 24, 25, 26, 28, 29, 31, 32, 33, 34, 45, 46]

  [5] C3_DA_dis_limit
      Sensitivity score: 0.700 | Priority: MEDIUM
      Dual change: max=104.91, mean=15.82
      Active-set change: +0 intervals
      Additional binding intervals in predicted scenario: [16, 21]
      Additional binding intervals in actual scenario: [14, 15]
      Diagnosis: Maximum dual change is 104.9, indicating that forecast error materially changed the marginal value of this constraint

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 13.87
    Dominant constraint: C1_DA_PV_balance (contribution 40.8%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 23.18
    Dominant constraint: C5_DA_SOC_dyn_22 (contribution 2.5%)

  SOC_DA:
    Maximum change: 0.87, mean change: 0.29
    Dominant constraint: C5_DA_SOC_dyn_22 (contribution 2.5%)

  P_PV_DA:
    Maximum change: 27.00, mean change: 7.18
    Dominant constraint: C8_DA_POI_export (contribution 45.5%)

  P_PV2B_DA:
    Maximum change: 12.71, mean change: 0.53
    Dominant constraint: C8_DA_POI_export (contribution 61.1%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C8_DA_POI_export (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.33
    Dominant constraint: C1_DA_PV_balance (contribution 46.7%)

  P_dis_RT:
    Maximum change: 50.00, mean change: 11.38
    Dominant constraint: C8_DA_POI_export (contribution 47.9%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 17.12
    Dominant constraint: C5_DA_SOC_dyn_22 (contribution 2.5%)

  SOC_RT:
    Maximum change: 0.64, mean change: 0.28
    Dominant constraint: C5_DA_SOC_dyn_22 (contribution 2.5%)

  P_PV_RT:
    Maximum change: 32.55, mean change: 4.30
    Dominant constraint: C1_RT_PV_balance (contribution 47.6%)

  P_PV2B_RT:
    Maximum change: 34.43, mean change: 3.42
    Dominant constraint: C1_RT_PV_balance (contribution 40.1%)

  P_curt_RT:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C8_DA_POI_export (contribution 0.0%)

  u_RT:
    Maximum change: 1.00, mean change: 0.35
    Dominant constraint: C8_DA_POI_export (contribution 43.3%)

[Improvement Suggestions]
  Showing top 83 of 83 suggestions

  🔴 [HIGH] C8_DA_POI_export (sensitivity=0.820)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [14, 15]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 420.8, mean dual change is 51.6, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+122.59, MAE=123.31
    -> [Relax] Relax the boundary of C8_DA_POI_export moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C8_DA_POI_export in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +122.59); introduce an asymmetric margin in C8_DA_POI_export to leave more buffer for overestimation

  🔴 [HIGH] C4_RT_dis_ramp_up (sensitivity=0.756)
    Evidence: The forecast scenario is additionally binding for 5 intervals (intervals [4, 17, 23, 27, 36, 44]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error

  🔴 [HIGH] C4_DA_ch_limit (sensitivity=0.727)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [5, 8, 9, 10, 13, 14, 15, 22]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 61.7, mean dual change is 8.0, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+122.59, MAE=123.31
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C4_DA_ch_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +122.59); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for overestimation

  🔴 [HIGH] C3_RT_ch_limit (sensitivity=0.705)
    Evidence: The forecast scenario is additionally binding for 17 intervals (intervals [0, 1, 3, 5, 8, 12, 15, 18, 20, 24, 25, 26, 28, 29, 31, 32, 33, 34, 45, 46]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=+48.62, MAE=50.46
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +48.62); introduce an asymmetric margin in C3_RT_ch_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C3_DA_dis_limit (sensitivity=0.700)
    Evidence: Maximum dual change is 104.9, mean dual change is 15.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C3_DA_dis_limit in the objective to reduce sensitivity to forecast error

  🟡 [MEDIUM] C2_RT_dis_limit (sensitivity=0.661)
    Evidence: The actual scenario is additionally binding for 10 intervals (intervals [5, 15, 18, 22, 24, 28, 31, 32, 33, 34, 43, 45, 46]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked

  🟡 [MEDIUM] C5_RT_ch_ramp_down (sensitivity=0.620)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [1, 4, 9, 13, 17, 27, 44]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.590)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [5, 15, 21, 24, 28, 42]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.527)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [2, 7, 10, 15, 24, 43]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C9_RT_POI_export (sensitivity=0.523)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [32, 33, 34, 35]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=+48.62, MAE=50.46
    -> [Relax] Relax the boundary of C9_RT_POI_export moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +48.62); introduce an asymmetric margin in C9_RT_POI_export to leave more buffer for overestimation

  🟡 [MEDIUM] C10_RT_POI_import (sensitivity=0.420)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [0, 1, 3, 8, 12]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C10_RT_POI_import moderately to leave buffer against forecast error

  🟢 [LOW] C1_DA_PV_balance (sensitivity=0.400)
    Evidence: Maximum dual change is 180.9, mean dual change is 71.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C1_DA_PV_balance in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 13133.3, mean dual change is 13133.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 13133.3, mean dual change is 13133.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 12855.6, mean dual change is 12855.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 12855.6, mean dual change is 12855.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 12855.6, mean dual change is 12855.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 12855.6, mean dual change is 12855.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 12855.6, mean dual change is 12855.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 12855.6, mean dual change is 12855.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 11769.1, mean dual change is 11769.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 11769.1, mean dual change is 11769.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 11769.1, mean dual change is 11769.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 11769.1, mean dual change is 11769.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 13133.3, mean dual change is 13133.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 11769.1, mean dual change is 11769.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 11769.1, mean dual change is 11769.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 18999.1, mean dual change is 18999.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 13133.3, mean dual change is 13133.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 13133.3, mean dual change is 13133.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 13133.3, mean dual change is 13133.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 12855.6, mean dual change is 12855.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 12855.6, mean dual change is 12855.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 12855.6, mean dual change is 12855.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 12855.6, mean dual change is 12855.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 8341.2, mean dual change is 8341.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 8341.2, mean dual change is 8341.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 8341.2, mean dual change is 8341.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 8341.2, mean dual change is 8341.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 8341.2, mean dual change is 8341.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 8341.2, mean dual change is 8341.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 9849.6, mean dual change is 9849.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 9849.6, mean dual change is 9849.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 9849.6, mean dual change is 9849.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 9849.6, mean dual change is 9849.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 9849.6, mean dual change is 9849.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 9849.6, mean dual change is 9849.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 8341.2, mean dual change is 8341.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 9849.6, mean dual change is 9849.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 9849.6, mean dual change is 9849.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 9849.6, mean dual change is 9849.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 9849.6, mean dual change is 9849.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 9849.6, mean dual change is 9849.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 9849.6, mean dual change is 9849.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 9849.6, mean dual change is 9849.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 9849.6, mean dual change is 9849.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 9849.6, mean dual change is 9849.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 9849.6, mean dual change is 9849.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 8341.2, mean dual change is 8341.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 9849.6, mean dual change is 9849.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 9849.6, mean dual change is 9849.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 9849.6, mean dual change is 9849.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 9849.6, mean dual change is 9849.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 9849.6, mean dual change is 9849.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 9703.3, mean dual change is 9703.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 9703.3, mean dual change is 9703.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 9703.3, mean dual change is 9703.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 9703.3, mean dual change is 9703.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 9703.3, mean dual change is 9703.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 8341.2, mean dual change is 8341.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 9703.3, mean dual change is 9703.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 9703.3, mean dual change is 9703.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 9703.3, mean dual change is 9703.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 9703.3, mean dual change is 9703.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 8229.3, mean dual change is 8229.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 14271.8, mean dual change is 14271.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 14271.8, mean dual change is 14271.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 8341.2, mean dual change is 8341.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 8341.2, mean dual change is 8341.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 8341.2, mean dual change is 8341.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 8341.2, mean dual change is 8341.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 8341.2, mean dual change is 8341.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C9_DA_POI_import (sensitivity=0.300)

[Overall Diagnosis]
  Highly sensitive constraints: ['C8_DA_POI_export', 'C4_RT_dis_ramp_up', 'C4_DA_ch_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+122.59) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250913 (|objective_diff|=187,481.24)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 218,728.96
  Actual scenario: 31,247.72
  Difference: -187,481.24 (-85.7%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C4_DA_ch_limit
      Sensitivity score: 0.877 | Priority: HIGH
      Dual change: max=69.27, mean=13.02
      Active-set change: +8 intervals
      Additional binding intervals in predicted scenario: [0, 1, 2, 5, 6, 7, 8, 11, 13, 14]
      Additional binding intervals in actual scenario: [15, 17]
      Diagnosis: Maximum dual change is 69.3, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 8 more intervals than the actual scenario; Additional binding intervals: [0, 1, 2, 5, 6, 7, 8, 11, 13, 14]

  [2] C8_DA_POI_export
      Sensitivity score: 0.820 | Priority: HIGH
      Dual change: max=109.89, mean=15.15
      Active-set change: -2 intervals
      Additional binding intervals in predicted scenario: [13, 14]
      Additional binding intervals in actual scenario: [16, 17, 19, 20]
      Diagnosis: Maximum dual change is 109.9, indicating that forecast error materially changed the marginal value of this constraint; The actual scenario is binding for 2 more intervals than the forecast scenario

  [3] C3_DA_dis_limit
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=240.63, mean=22.54
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [15, 16, 17, 19, 20]
      Additional binding intervals in actual scenario: [1, 7, 13, 14]
      Diagnosis: Maximum dual change is 240.6, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [15, 16, 17, 19, 20]

  [4] C9_RT_POI_export
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=39.91, mean=3.82
      Active-set change: -5 intervals
      Additional binding intervals in actual scenario: [25, 26, 34, 39, 40]
      Diagnosis: The actual scenario is binding for 5 more intervals than the forecast scenario

  [5] C4_RT_dis_ramp_up
      Sensitivity score: 0.703 | Priority: HIGH
      Dual change: max=25.70, mean=1.03
      Active-set change: +6 intervals
      Additional binding intervals in predicted scenario: [12, 15, 18, 20, 39, 46]
      Diagnosis: The forecast scenario is binding for 6 more intervals than the actual scenario; Additional binding intervals: [12, 15, 18, 20, 39, 46]

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 12.13
    Dominant constraint: C1_DA_PV_balance (contribution 67.1%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 11.79
    Dominant constraint: C5_DA_SOC_dyn_20 (contribution 4.0%)

  SOC_DA:
    Maximum change: 0.63, mean change: 0.26
    Dominant constraint: C5_DA_SOC_dyn_20 (contribution 4.0%)

  P_PV_DA:
    Maximum change: 27.00, mean change: 5.71
    Dominant constraint: C1_DA_PV_balance (contribution 55.0%)

  P_PV2B_DA:
    Maximum change: 50.00, mean change: 4.32
    Dominant constraint: C1_DA_PV_balance (contribution 42.7%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.46
    Dominant constraint: C1_DA_PV_balance (contribution 55.0%)

  P_dis_RT:
    Maximum change: 50.00, mean change: 11.10
    Dominant constraint: C1_DA_PV_balance (contribution 47.7%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 10.04
    Dominant constraint: C5_DA_SOC_dyn_20 (contribution 4.0%)

  SOC_RT:
    Maximum change: 0.73, mean change: 0.26
    Dominant constraint: C5_DA_SOC_dyn_20 (contribution 3.8%)

  P_PV_RT:
    Maximum change: 44.79, mean change: 4.25
    Dominant constraint: C1_RT_PV_balance (contribution 25.7%)

  P_PV2B_RT:
    Maximum change: 50.00, mean change: 3.18
    Dominant constraint: C3_RT_ch_limit (contribution 29.6%)

  P_curt_RT:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  u_RT:
    Maximum change: 1.00, mean change: 0.38
    Dominant constraint: C1_DA_PV_balance (contribution 48.6%)

[Improvement Suggestions]
  Showing top 85 of 85 suggestions

  🔴 [HIGH] C4_DA_ch_limit (sensitivity=0.877)
    Evidence: The forecast scenario is additionally binding for 8 intervals (intervals [0, 1, 2, 5, 6, 7, 8, 11, 13, 14]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 69.3, mean dual change is 13.0, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+109.94, MAE=110.37
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C4_DA_ch_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +109.94); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for overestimation

  🔴 [HIGH] C8_DA_POI_export (sensitivity=0.820)
    Evidence: The actual scenario is additionally binding for 2 intervals (intervals [16, 17, 19, 20]), indicating that forecast error hid the need for this constraint
    Evidence: Maximum dual change is 109.9, mean dual change is 15.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Tighten] Add a safety margin to C8_DA_POI_export to prevent forecast error from causing the constraint to be overlooked
    -> [Objective improvement] Introduce a robustness penalty related to C8_DA_POI_export in the objective to reduce sensitivity to forecast error

  🔴 [HIGH] C3_DA_dis_limit (sensitivity=0.760)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [15, 16, 17, 19, 20]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 240.6, mean dual change is 22.5, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+109.94, MAE=110.37
    -> [Relax] Relax the boundary of C3_DA_dis_limit moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C3_DA_dis_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +109.94); introduce an asymmetric margin in C3_DA_dis_limit to leave more buffer for overestimation

  🔴 [HIGH] C9_RT_POI_export (sensitivity=0.760)
    Evidence: The actual scenario is additionally binding for 5 intervals (intervals [25, 26, 34, 39, 40]), indicating that forecast error hid the need for this constraint
    Evidence: Related forecast error: lambda_RT, bias=+33.76, MAE=38.57
    -> [Tighten] Add a safety margin to C9_RT_POI_export to prevent forecast error from causing the constraint to be overlooked
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +33.76); introduce an asymmetric margin in C9_RT_POI_export to leave more buffer for overestimation

  🔴 [HIGH] C4_RT_dis_ramp_up (sensitivity=0.703)
    Evidence: The forecast scenario is additionally binding for 6 intervals (intervals [12, 15, 18, 20, 39, 46]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C3_RT_ch_limit (sensitivity=0.685)
    Evidence: The forecast scenario is additionally binding for 8 intervals (intervals [2, 3, 10, 13, 14, 15, 16, 17, 21, 22, 28, 43, 46, 47]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=+33.76, MAE=38.57
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +33.76); introduce an asymmetric margin in C3_RT_ch_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C5_RT_ch_ramp_down (sensitivity=0.582)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [3, 5, 10, 12, 18, 43]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.573)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [14, 16, 21, 25, 42]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=+33.76, MAE=38.57
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +33.76); introduce an asymmetric margin in C4_RT_dis_ramp_down to leave more buffer for overestimation

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.527)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [0, 6, 9, 42]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C9_DA_POI_import (sensitivity=0.480)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [0, 2, 5, 8]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C9_DA_POI_import moderately to leave buffer against forecast error

  🟡 [MEDIUM] C2_RT_dis_limit (sensitivity=0.451)
    Evidence: Related forecast error: lambda_RT, bias=+33.76, MAE=38.57
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +33.76); introduce an asymmetric margin in C2_RT_dis_limit to leave more buffer for overestimation

  🟢 [LOW] C1_DA_PV_balance (sensitivity=0.400)
    Evidence: Maximum dual change is 394.1, mean dual change is 99.1, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+109.94, MAE=110.37
    -> [Objective improvement] Introduce a robustness penalty related to C1_DA_PV_balance in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +109.94); introduce an asymmetric margin in C1_DA_PV_balance to leave more buffer for overestimation

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 20204.7, mean dual change is 20204.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 20204.7, mean dual change is 20204.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 16050.7, mean dual change is 16050.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 16050.7, mean dual change is 16050.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 16050.7, mean dual change is 16050.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 16050.7, mean dual change is 16050.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 16050.7, mean dual change is 16050.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 15777.8, mean dual change is 15777.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 15777.8, mean dual change is 15777.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 15777.8, mean dual change is 15777.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 15777.8, mean dual change is 15777.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 15777.8, mean dual change is 15777.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 13900.6, mean dual change is 13900.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 28298.6, mean dual change is 28298.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 28298.6, mean dual change is 28298.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 28298.6, mean dual change is 28298.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 28298.6, mean dual change is 28298.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 13900.6, mean dual change is 13900.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 13900.6, mean dual change is 13900.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 13900.6, mean dual change is 13900.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 13900.6, mean dual change is 13900.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 13900.6, mean dual change is 13900.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 13900.6, mean dual change is 13900.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 13900.6, mean dual change is 13900.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 6354.7, mean dual change is 6354.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 6354.7, mean dual change is 6354.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 6354.7, mean dual change is 6354.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 6354.7, mean dual change is 6354.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 6354.7, mean dual change is 6354.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 6354.7, mean dual change is 6354.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 6354.7, mean dual change is 6354.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 6354.7, mean dual change is 6354.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 6354.7, mean dual change is 6354.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 6354.7, mean dual change is 6354.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 6354.7, mean dual change is 6354.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 6354.7, mean dual change is 6354.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 6354.7, mean dual change is 6354.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 6354.7, mean dual change is 6354.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 6354.7, mean dual change is 6354.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 6354.7, mean dual change is 6354.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 6204.9, mean dual change is 6204.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 6204.9, mean dual change is 6204.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 6204.9, mean dual change is 6204.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 4794.3, mean dual change is 4794.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 4794.3, mean dual change is 4794.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 3988.0, mean dual change is 3988.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 3988.0, mean dual change is 3988.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 6354.7, mean dual change is 6354.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 3988.0, mean dual change is 3988.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 3988.0, mean dual change is 3988.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 3988.0, mean dual change is 3988.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 3988.0, mean dual change is 3988.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 3988.0, mean dual change is 3988.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 3988.0, mean dual change is 3988.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 3988.0, mean dual change is 3988.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 3988.0, mean dual change is 3988.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 3988.0, mean dual change is 3988.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 3988.0, mean dual change is 3988.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 6354.7, mean dual change is 6354.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 3988.0, mean dual change is 3988.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 3988.0, mean dual change is 3988.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 3988.0, mean dual change is 3988.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 10287.7, mean dual change is 10287.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 10287.7, mean dual change is 10287.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 10287.7, mean dual change is 10287.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 10287.7, mean dual change is 10287.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_47 (sensitivity=0.400)
    Evidence: Maximum dual change is 10287.7, mean dual change is 10287.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_47 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 6354.7, mean dual change is 6354.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 6354.7, mean dual change is 6354.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 6354.7, mean dual change is 6354.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 6354.7, mean dual change is 6354.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 6354.7, mean dual change is 6354.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C10_RT_POI_import (sensitivity=0.300)

[Overall Diagnosis]
  Highly sensitive constraints: ['C4_DA_ch_limit', 'C8_DA_POI_export', 'C3_DA_dis_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+109.94) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250916 (|objective_diff|=172,955.47)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 190,671.70
  Actual scenario: 17,716.23
  Difference: -172,955.47 (-90.7%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C4_DA_ch_limit
      Sensitivity score: 1.000 | Priority: HIGH
      Dual change: max=320.06, mean=27.31
      Active-set change: +8 intervals
      Additional binding intervals in predicted scenario: [0, 5, 11, 12, 13, 14, 15, 21, 22, 23]
      Additional binding intervals in actual scenario: [9, 10]
      Diagnosis: Maximum dual change is 320.1, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 8 more intervals than the actual scenario; Additional binding intervals: [0, 5, 11, 12, 13, 14, 15, 21, 22, 23]

  [2] C3_DA_dis_limit
      Sensitivity score: 0.940 | Priority: HIGH
      Dual change: max=172.93, mean=16.31
      Active-set change: -4 intervals
      Additional binding intervals in predicted scenario: [20]
      Additional binding intervals in actual scenario: [11, 14, 17, 18, 23]
      Diagnosis: Maximum dual change is 172.9, indicating that forecast error materially changed the marginal value of this constraint; The actual scenario is binding for 4 more intervals than the forecast scenario

  [3] C8_DA_POI_export
      Sensitivity score: 0.820 | Priority: HIGH
      Dual change: max=457.17, mean=19.81
      Active-set change: +2 intervals
      Additional binding intervals in predicted scenario: [17, 18]
      Diagnosis: Maximum dual change is 457.2, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 2 more intervals than the actual scenario; Additional binding intervals: [17, 18]

  [4] C2_RT_dis_limit
      Sensitivity score: 0.750 | Priority: HIGH
      Dual change: max=37.46, mean=4.58
      Active-set change: -6 intervals
      Additional binding intervals in predicted scenario: [13, 31, 33, 35, 36]
      Additional binding intervals in actual scenario: [9, 11, 14, 20, 22, 29, 30, 32, 37, 41, 43]
      Diagnosis: The actual scenario is binding for 6 more intervals than the forecast scenario

  [5] C3_RT_ch_limit
      Sensitivity score: 0.672 | Priority: MEDIUM
      Dual change: max=17.96, mean=2.50
      Active-set change: +7 intervals
      Additional binding intervals in predicted scenario: [4, 6, 9, 11, 12, 20, 25, 29, 30, 37, 38, 39, 41, 42, 43]
      Additional binding intervals in actual scenario: [0, 7, 8, 15, 16, 23, 33, 36]
      Diagnosis: The forecast scenario is binding for 7 more intervals than the actual scenario; Additional binding intervals: [4, 6, 9, 11, 12, 20, 25, 29, 30, 37, 38, 39, 41, 42, 43]

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 17.40
    Dominant constraint: C1_DA_PV_balance (contribution 52.2%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 18.14
    Dominant constraint: C5_DA_SOC_dyn_21 (contribution 4.4%)

  SOC_DA:
    Maximum change: 0.54, mean change: 0.23
    Dominant constraint: C5_DA_SOC_dyn_21 (contribution 4.4%)

  P_PV_DA:
    Maximum change: 29.37, mean change: 8.12
    Dominant constraint: C1_DA_PV_balance (contribution 46.0%)

  P_PV2B_DA:
    Maximum change: 50.00, mean change: 4.17
    Dominant constraint: C4_DA_ch_limit (contribution 47.8%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.33
    Dominant constraint: C1_DA_PV_balance (contribution 54.0%)

  P_dis_RT:
    Maximum change: 50.00, mean change: 14.08
    Dominant constraint: C1_DA_PV_balance (contribution 57.6%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 10.24
    Dominant constraint: C5_DA_SOC_dyn_21 (contribution 4.4%)

  SOC_RT:
    Maximum change: 0.47, mean change: 0.17
    Dominant constraint: C5_DA_SOC_dyn_21 (contribution 4.4%)

  P_PV_RT:
    Maximum change: 44.94, mean change: 4.93
    Dominant constraint: C1_DA_PV_balance (contribution 31.5%)

  P_PV2B_RT:
    Maximum change: 50.00, mean change: 4.74
    Dominant constraint: C1_DA_PV_balance (contribution 31.6%)

  P_curt_RT:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  u_RT:
    Maximum change: 1.00, mean change: 0.33
    Dominant constraint: C1_DA_PV_balance (contribution 56.7%)

[Improvement Suggestions]
  Showing top 82 of 82 suggestions

  🔴 [HIGH] C4_DA_ch_limit (sensitivity=1.000)
    Evidence: The forecast scenario is additionally binding for 8 intervals (intervals [0, 5, 11, 12, 13, 14, 15, 21, 22, 23]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 320.1, mean dual change is 27.3, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+132.30, MAE=147.75
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C4_DA_ch_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +132.30); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for overestimation

  🔴 [HIGH] C3_DA_dis_limit (sensitivity=0.940)
    Evidence: The actual scenario is additionally binding for 4 intervals (intervals [11, 14, 17, 18, 23]), indicating that forecast error hid the need for this constraint
    Evidence: Maximum dual change is 172.9, mean dual change is 16.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Tighten] Add a safety margin to C3_DA_dis_limit to prevent forecast error from causing the constraint to be overlooked
    -> [Objective improvement] Introduce a robustness penalty related to C3_DA_dis_limit in the objective to reduce sensitivity to forecast error

  🔴 [HIGH] C8_DA_POI_export (sensitivity=0.820)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [17, 18]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 457.2, mean dual change is 19.8, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+132.30, MAE=147.75
    -> [Relax] Relax the boundary of C8_DA_POI_export moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C8_DA_POI_export in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +132.30); introduce an asymmetric margin in C8_DA_POI_export to leave more buffer for overestimation

  🔴 [HIGH] C2_RT_dis_limit (sensitivity=0.750)
    Evidence: The actual scenario is additionally binding for 6 intervals (intervals [9, 11, 14, 20, 22, 29, 30, 32, 37, 41, 43]), indicating that forecast error hid the need for this constraint
    Evidence: Related forecast error: lambda_RT, bias=+27.03, MAE=30.53
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +27.03); introduce an asymmetric margin in C2_RT_dis_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C3_RT_ch_limit (sensitivity=0.672)
    Evidence: The forecast scenario is additionally binding for 7 intervals (intervals [4, 6, 9, 11, 12, 20, 25, 29, 30, 37, 38, 39, 41, 42, 43]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error

  🟡 [MEDIUM] C4_RT_dis_ramp_up (sensitivity=0.645)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [8, 11, 16, 21, 28, 30, 33, 40]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.641)
    Evidence: The forecast scenario is additionally binding for 5 intervals (intervals [0, 9, 14, 20, 24, 27, 37]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_down (sensitivity=0.589)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [6, 10, 16, 21, 25, 28]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.543)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [9, 13, 22, 31, 34, 42]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=+27.03, MAE=30.53
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +27.03); introduce an asymmetric margin in C4_RT_dis_ramp_down to leave more buffer for overestimation

  🟢 [LOW] C1_DA_PV_balance (sensitivity=0.400)
    Evidence: Maximum dual change is 355.4, mean dual change is 122.7, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+132.30, MAE=147.75
    -> [Objective improvement] Introduce a robustness penalty related to C1_DA_PV_balance in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +132.30); introduce an asymmetric margin in C1_DA_PV_balance to leave more buffer for overestimation

  🟢 [LOW] C2_DA_PV_must_offer (sensitivity=0.400)
    Evidence: Maximum dual change is 126.5, mean dual change is 5.3, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+132.30, MAE=147.75
    -> [Objective improvement] Introduce a robustness penalty related to C2_DA_PV_must_offer in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +132.30); introduce an asymmetric margin in C2_DA_PV_must_offer to leave more buffer for overestimation

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 20211.6, mean dual change is 20211.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 20211.6, mean dual change is 20211.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 19591.1, mean dual change is 19591.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 23778.5, mean dual change is 23778.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 23778.5, mean dual change is 23778.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 34925.8, mean dual change is 34925.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 34925.8, mean dual change is 34925.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 34925.8, mean dual change is 34925.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 34925.8, mean dual change is 34925.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 33639.7, mean dual change is 33639.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 33639.7, mean dual change is 33639.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 33639.7, mean dual change is 33639.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 20211.6, mean dual change is 20211.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 33639.7, mean dual change is 33639.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 41999.9, mean dual change is 41999.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 29098.2, mean dual change is 29098.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 29098.2, mean dual change is 29098.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 20211.6, mean dual change is 20211.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 20211.6, mean dual change is 20211.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 20211.6, mean dual change is 20211.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 19591.1, mean dual change is 19591.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 19591.1, mean dual change is 19591.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 19591.1, mean dual change is 19591.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 19591.1, mean dual change is 19591.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 6983.4, mean dual change is 6983.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 6983.4, mean dual change is 6983.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 6983.4, mean dual change is 6983.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 6983.4, mean dual change is 6983.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 6983.4, mean dual change is 6983.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 6965.7, mean dual change is 6965.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 6965.7, mean dual change is 6965.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 6965.7, mean dual change is 6965.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 6965.7, mean dual change is 6965.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 6965.7, mean dual change is 6965.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 6965.7, mean dual change is 6965.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 6965.7, mean dual change is 6965.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 6983.4, mean dual change is 6983.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 6965.7, mean dual change is 6965.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 6965.7, mean dual change is 6965.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 6965.7, mean dual change is 6965.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 6965.7, mean dual change is 6965.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 6965.7, mean dual change is 6965.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 6965.7, mean dual change is 6965.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 6965.7, mean dual change is 6965.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 6965.7, mean dual change is 6965.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 6965.7, mean dual change is 6965.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 6965.7, mean dual change is 6965.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 6983.4, mean dual change is 6983.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 6965.7, mean dual change is 6965.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 6965.7, mean dual change is 6965.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 6965.7, mean dual change is 6965.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 4375.9, mean dual change is 4375.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 4375.9, mean dual change is 4375.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 2175.0, mean dual change is 2175.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 2175.0, mean dual change is 2175.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 9475.1, mean dual change is 9475.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 9475.1, mean dual change is 9475.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 9475.1, mean dual change is 9475.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 6983.4, mean dual change is 6983.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 9475.1, mean dual change is 9475.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 9475.1, mean dual change is 9475.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 9475.1, mean dual change is 9475.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 9475.1, mean dual change is 9475.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 6983.4, mean dual change is 6983.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 6983.4, mean dual change is 6983.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 6983.4, mean dual change is 6983.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 6983.4, mean dual change is 6983.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 6983.4, mean dual change is 6983.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C10_RT_POI_import (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0, 7, 8]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C10_RT_POI_import to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C9_DA_POI_import (sensitivity=0.300)

  🟢 [LOW] C9_RT_POI_export (sensitivity=0.300)

[Overall Diagnosis]
  Highly sensitive constraints: ['C4_DA_ch_limit', 'C3_DA_dis_limit', 'C8_DA_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+132.30) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250914 (|objective_diff|=168,214.82)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 200,155.46
  Actual scenario: 31,940.64
  Difference: -168,214.82 (-84.0%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C4_DA_ch_limit
      Sensitivity score: 1.000 | Priority: HIGH
      Dual change: max=106.39, mean=16.18
      Active-set change: +7 intervals
      Additional binding intervals in predicted scenario: [1, 2, 3, 5, 7, 11, 12, 13, 23]
      Additional binding intervals in actual scenario: [9, 18]
      Diagnosis: Maximum dual change is 106.4, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 7 more intervals than the actual scenario; Additional binding intervals: [1, 2, 3, 5, 7, 11, 12, 13, 23]

  [2] C8_DA_POI_export
      Sensitivity score: 0.820 | Priority: HIGH
      Dual change: max=287.23, mean=34.05
      Active-set change: +2 intervals
      Additional binding intervals in predicted scenario: [13, 14, 15, 20]
      Additional binding intervals in actual scenario: [16, 17]
      Diagnosis: Maximum dual change is 287.2, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 2 more intervals than the actual scenario; Additional binding intervals: [13, 14, 15, 20]

  [3] C4_RT_dis_ramp_up
      Sensitivity score: 0.699 | Priority: MEDIUM
      Dual change: max=24.72, mean=1.76
      Active-set change: +6 intervals
      Additional binding intervals in predicted scenario: [5, 10, 16, 18, 23, 42, 44]
      Additional binding intervals in actual scenario: [24]
      Diagnosis: The forecast scenario is binding for 6 more intervals than the actual scenario; Additional binding intervals: [5, 10, 16, 18, 23, 42, 44]

  [4] C4_RT_dis_ramp_down
      Sensitivity score: 0.685 | Priority: MEDIUM
      Dual change: max=21.22, mean=0.81
      Active-set change: +6 intervals
      Additional binding intervals in predicted scenario: [6, 12, 17, 19, 40, 43, 45]
      Additional binding intervals in actual scenario: [42]
      Diagnosis: The forecast scenario is binding for 6 more intervals than the actual scenario; Additional binding intervals: [6, 12, 17, 19, 40, 43, 45]

  [5] C2_RT_dis_limit
      Sensitivity score: 0.671 | Priority: MEDIUM
      Dual change: max=17.84, mean=2.92
      Active-set change: -5 intervals
      Additional binding intervals in predicted scenario: [27, 30, 33, 34, 42]
      Additional binding intervals in actual scenario: [6, 11, 12, 17, 19, 24, 29, 41, 43, 45]
      Diagnosis: The actual scenario is binding for 5 more intervals than the forecast scenario

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 15.47
    Dominant constraint: C1_DA_PV_balance (contribution 64.0%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 16.71
    Dominant constraint: C5_DA_SOC_dyn_23 (contribution 3.1%)

  SOC_DA:
    Maximum change: 0.89, mean change: 0.33
    Dominant constraint: C5_DA_SOC_dyn_23 (contribution 3.0%)

  P_PV_DA:
    Maximum change: 27.00, mean change: 6.77
    Dominant constraint: C1_DA_PV_balance (contribution 39.7%)

  P_PV2B_DA:
    Maximum change: 50.00, mean change: 5.68
    Dominant constraint: C1_DA_PV_balance (contribution 27.1%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.38
    Dominant constraint: C1_DA_PV_balance (contribution 54.1%)

  P_dis_RT:
    Maximum change: 30.00, mean change: 7.90
    Dominant constraint: C1_DA_PV_balance (contribution 38.1%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 13.41
    Dominant constraint: C1_DA_PV_balance (contribution 3.2%)

  SOC_RT:
    Maximum change: 0.59, mean change: 0.22
    Dominant constraint: C1_DA_PV_balance (contribution 10.6%)

  P_PV_RT:
    Maximum change: 22.77, mean change: 3.04
    Dominant constraint: C1_DA_PV_balance (contribution 37.8%)

  P_PV2B_RT:
    Maximum change: 25.52, mean change: 2.25
    Dominant constraint: C1_DA_PV_balance (contribution 50.3%)

  P_curt_RT:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  u_RT:
    Maximum change: 1.00, mean change: 0.29
    Dominant constraint: C1_DA_PV_balance (contribution 36.6%)

[Improvement Suggestions]
  Showing top 83 of 83 suggestions

  🔴 [HIGH] C4_DA_ch_limit (sensitivity=1.000)
    Evidence: The forecast scenario is additionally binding for 7 intervals (intervals [1, 2, 3, 5, 7, 11, 12, 13, 23]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 106.4, mean dual change is 16.2, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+105.34, MAE=111.07
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C4_DA_ch_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +105.34); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for overestimation

  🔴 [HIGH] C8_DA_POI_export (sensitivity=0.820)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [13, 14, 15, 20]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 287.2, mean dual change is 34.0, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+105.34, MAE=111.07
    -> [Relax] Relax the boundary of C8_DA_POI_export moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C8_DA_POI_export in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +105.34); introduce an asymmetric margin in C8_DA_POI_export to leave more buffer for overestimation

  🟡 [MEDIUM] C4_RT_dis_ramp_up (sensitivity=0.699)
    Evidence: The forecast scenario is additionally binding for 6 intervals (intervals [5, 10, 16, 18, 23, 42, 44]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.685)
    Evidence: The forecast scenario is additionally binding for 6 intervals (intervals [6, 12, 17, 19, 40, 43, 45]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C2_RT_dis_limit (sensitivity=0.671)
    Evidence: The actual scenario is additionally binding for 5 intervals (intervals [6, 11, 12, 17, 19, 24, 29, 41, 43, 45]), indicating that forecast error hid the need for this constraint
    Evidence: Related forecast error: f_PV_DA, bias=+0.06, MAE=0.06
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked
    -> [Asymmetric constraint] f_PV_DA is systematically overestimated (bias +0.06); introduce an asymmetric margin in C2_RT_dis_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C3_RT_ch_limit (sensitivity=0.665)
    Evidence: The forecast scenario is additionally binding for 6 intervals (intervals [6, 11, 14, 15, 21, 23, 24, 29, 43, 45]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=+35.25, MAE=37.85
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +35.25); introduce an asymmetric margin in C3_RT_ch_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C3_DA_dis_limit (sensitivity=0.570)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [16, 17, 18, 22]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 52.4, mean dual change is 6.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of C3_DA_dis_limit moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C3_DA_dis_limit in the objective to reduce sensitivity to forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_down (sensitivity=0.517)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [1, 10, 15, 18, 23]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C9_RT_POI_export (sensitivity=0.493)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [25, 29, 31, 32]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C9_RT_POI_export moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.482)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [0, 7, 12, 17, 19]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C10_RT_POI_import (sensitivity=0.480)
    Evidence: The actual scenario is additionally binding for 3 intervals (intervals [12, 17, 18, 19, 20]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C10_RT_POI_import to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C1_DA_PV_balance (sensitivity=0.400)
    Evidence: Maximum dual change is 146.4, mean dual change is 77.9, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+105.34, MAE=111.07
    -> [Objective improvement] Introduce a robustness penalty related to C1_DA_PV_balance in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +105.34); introduce an asymmetric margin in C1_DA_PV_balance to leave more buffer for overestimation

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 19615.9, mean dual change is 19615.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 19615.9, mean dual change is 19615.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 16694.6, mean dual change is 16694.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 16694.6, mean dual change is 16694.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 16694.6, mean dual change is 16694.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 16694.6, mean dual change is 16694.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 16694.6, mean dual change is 16694.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 16694.6, mean dual change is 16694.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 15658.9, mean dual change is 15658.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 15658.9, mean dual change is 15658.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 15658.9, mean dual change is 15658.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 15658.9, mean dual change is 15658.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 19615.9, mean dual change is 19615.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 15658.9, mean dual change is 15658.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 15658.9, mean dual change is 15658.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 15658.9, mean dual change is 15658.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 22217.7, mean dual change is 22217.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 16694.6, mean dual change is 16694.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 16694.6, mean dual change is 16694.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 16694.6, mean dual change is 16694.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 16694.6, mean dual change is 16694.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 16694.6, mean dual change is 16694.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 16694.6, mean dual change is 16694.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 16694.6, mean dual change is 16694.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 8245.3, mean dual change is 8245.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 8245.3, mean dual change is 8245.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 7550.2, mean dual change is 7550.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 7550.2, mean dual change is 7550.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 7550.2, mean dual change is 7550.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 6483.4, mean dual change is 6483.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 6483.4, mean dual change is 6483.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 6483.4, mean dual change is 6483.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 6483.4, mean dual change is 6483.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 6483.4, mean dual change is 6483.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 6483.4, mean dual change is 6483.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 6483.4, mean dual change is 6483.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 8245.3, mean dual change is 8245.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 6483.4, mean dual change is 6483.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 6483.4, mean dual change is 6483.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 6483.4, mean dual change is 6483.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 6483.4, mean dual change is 6483.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 6483.4, mean dual change is 6483.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 5151.7, mean dual change is 5151.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 5151.7, mean dual change is 5151.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 5151.7, mean dual change is 5151.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 5151.7, mean dual change is 5151.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 5151.7, mean dual change is 5151.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 8245.3, mean dual change is 8245.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 5151.7, mean dual change is 5151.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 5151.7, mean dual change is 5151.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 5151.7, mean dual change is 5151.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 5151.7, mean dual change is 5151.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 5151.7, mean dual change is 5151.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 5151.7, mean dual change is 5151.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 5151.7, mean dual change is 5151.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 5151.7, mean dual change is 5151.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 5151.7, mean dual change is 5151.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 5151.7, mean dual change is 5151.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 8245.3, mean dual change is 8245.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 5151.7, mean dual change is 5151.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 5151.7, mean dual change is 5151.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 5151.7, mean dual change is 5151.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 12460.9, mean dual change is 12460.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 12460.9, mean dual change is 12460.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 12460.9, mean dual change is 12460.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 8245.3, mean dual change is 8245.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 8245.3, mean dual change is 8245.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 7550.2, mean dual change is 7550.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 7550.2, mean dual change is 7550.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 7550.2, mean dual change is 7550.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C9_DA_POI_import (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [1, 3, 5, 7]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C9_DA_POI_import moderately to leave buffer against forecast error

[Overall Diagnosis]
  Highly sensitive constraints: ['C4_DA_ch_limit', 'C8_DA_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+105.34) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250912 (|objective_diff|=123,262.22)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 152,169.52
  Actual scenario: 28,907.30
  Difference: -123,262.22 (-81.0%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C3_DA_dis_limit
      Sensitivity score: 0.820 | Priority: HIGH
      Dual change: max=135.15, mean=18.30
      Active-set change: +2 intervals
      Additional binding intervals in predicted scenario: [15, 17, 18, 22]
      Additional binding intervals in actual scenario: [9, 12]
      Diagnosis: Maximum dual change is 135.1, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 2 more intervals than the actual scenario; Additional binding intervals: [15, 17, 18, 22]

  [2] C4_RT_dis_ramp_up
      Sensitivity score: 0.762 | Priority: HIGH
      Dual change: max=40.52, mean=2.42
      Active-set change: +7 intervals
      Additional binding intervals in predicted scenario: [11, 13, 15, 19, 23, 36, 38, 46]
      Additional binding intervals in actual scenario: [12]
      Diagnosis: The forecast scenario is binding for 7 more intervals than the actual scenario; Additional binding intervals: [11, 13, 15, 19, 23, 36, 38, 46]

  [3] C3_RT_ch_limit
      Sensitivity score: 0.747 | Priority: HIGH
      Dual change: max=36.85, mean=4.03
      Active-set change: +9 intervals
      Additional binding intervals in predicted scenario: [3, 10, 16, 17, 18, 22, 23, 24, 25, 26, 28, 29, 46, 47]
      Additional binding intervals in actual scenario: [6, 9, 13, 15, 34]
      Diagnosis: The forecast scenario is binding for 9 more intervals than the actual scenario; Additional binding intervals: [3, 10, 16, 17, 18, 22, 23, 24, 25, 26, 28, 29, 46, 47]

  [4] C5_RT_ch_ramp_down
      Sensitivity score: 0.729 | Priority: HIGH
      Dual change: max=32.32, mean=0.90
      Active-set change: +5 intervals
      Additional binding intervals in predicted scenario: [5, 8, 11, 13, 15, 19, 23, 36, 45]
      Additional binding intervals in actual scenario: [1, 9, 17, 21]
      Diagnosis: The forecast scenario is binding for 5 more intervals than the actual scenario; Additional binding intervals: [5, 8, 11, 13, 15, 19, 23, 36, 45]

  [5] C8_DA_POI_export
      Sensitivity score: 0.700 | Priority: MEDIUM
      Dual change: max=202.45, mean=31.71
      Active-set change: +0 intervals
      Additional binding intervals in predicted scenario: [12, 14]
      Additional binding intervals in actual scenario: [18, 19]
      Diagnosis: Maximum dual change is 202.4, indicating that forecast error materially changed the marginal value of this constraint

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 20.19
    Dominant constraint: C1_DA_PV_balance (contribution 47.9%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 17.34
    Dominant constraint: C1_DA_PV_balance (contribution 42.2%)

  SOC_DA:
    Maximum change: 1.00, mean change: 0.38
    Dominant constraint: C8_DA_POI_export (contribution 35.0%)

  P_PV_DA:
    Maximum change: 31.52, mean change: 6.61
    Dominant constraint: C8_DA_POI_export (contribution 39.4%)

  P_PV2B_DA:
    Maximum change: 50.00, mean change: 4.62
    Dominant constraint: C8_DA_POI_export (contribution 55.8%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C3_DA_dis_limit (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.46
    Dominant constraint: C1_DA_PV_balance (contribution 37.8%)

  P_dis_RT:
    Maximum change: 50.00, mean change: 13.85
    Dominant constraint: C8_DA_POI_export (contribution 32.7%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 11.21
    Dominant constraint: C6_RT_SOC_dyn_45 (contribution 2.4%)

  SOC_RT:
    Maximum change: 0.81, mean change: 0.27
    Dominant constraint: C6_RT_SOC_dyn_45 (contribution 2.3%)

  P_PV_RT:
    Maximum change: 67.05, mean change: 5.37
    Dominant constraint: C1_DA_PV_balance (contribution 20.4%)

  P_PV2B_RT:
    Maximum change: 50.00, mean change: 4.37
    Dominant constraint: C1_DA_PV_balance (contribution 27.0%)

  P_curt_RT:
    Maximum change: 53.37, mean change: 1.11
    Dominant constraint: C4_RT_dis_ramp_up (contribution 38.2%)

  u_RT:
    Maximum change: 1.00, mean change: 0.40
    Dominant constraint: C8_DA_POI_export (contribution 35.0%)

[Improvement Suggestions]
  Showing top 85 of 85 suggestions

  🔴 [HIGH] C3_DA_dis_limit (sensitivity=0.820)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [15, 17, 18, 22]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 135.1, mean dual change is 18.3, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+83.86, MAE=93.78
    -> [Relax] Relax the boundary of C3_DA_dis_limit moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C3_DA_dis_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +83.86); introduce an asymmetric margin in C3_DA_dis_limit to leave more buffer for overestimation

  🔴 [HIGH] C4_RT_dis_ramp_up (sensitivity=0.762)
    Evidence: The forecast scenario is additionally binding for 7 intervals (intervals [11, 13, 15, 19, 23, 36, 38, 46]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=+33.01, MAE=41.93
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +33.01); introduce an asymmetric margin in C4_RT_dis_ramp_up to leave more buffer for overestimation

  🔴 [HIGH] C3_RT_ch_limit (sensitivity=0.747)
    Evidence: The forecast scenario is additionally binding for 9 intervals (intervals [3, 10, 16, 17, 18, 22, 23, 24, 25, 26, 28, 29, 46, 47]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=+33.01, MAE=41.93
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +33.01); introduce an asymmetric margin in C3_RT_ch_limit to leave more buffer for overestimation

  🔴 [HIGH] C5_RT_ch_ramp_down (sensitivity=0.729)
    Evidence: The forecast scenario is additionally binding for 5 intervals (intervals [5, 8, 11, 13, 15, 19, 23, 36, 45]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C8_DA_POI_export (sensitivity=0.700)
    Evidence: Maximum dual change is 202.4, mean dual change is 31.7, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+83.86, MAE=93.78
    -> [Objective improvement] Introduce a robustness penalty related to C8_DA_POI_export in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +83.86); introduce an asymmetric margin in C8_DA_POI_export to leave more buffer for overestimation

  🟡 [MEDIUM] C4_DA_ch_limit (sensitivity=0.668)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [4, 6, 11, 15, 17]), indicating that forecast error hid the need for this constraint
    Evidence: Maximum dual change is 76.9, mean dual change is 6.1, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+83.86, MAE=93.78
    -> [Tighten] Add a safety margin to C4_DA_ch_limit to prevent forecast error from causing the constraint to be overlooked
    -> [Objective improvement] Introduce a robustness penalty related to C4_DA_ch_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +83.86); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.645)
    Evidence: The forecast scenario is additionally binding for 5 intervals (intervals [6, 9, 12, 14, 22, 35, 44]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.597)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [12, 14, 18, 26, 37, 44]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_DA, bias=+83.86, MAE=93.78
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +83.86); introduce an asymmetric margin in C4_RT_dis_ramp_down to leave more buffer for overestimation

  🟡 [MEDIUM] C2_RT_dis_limit (sensitivity=0.581)
    Evidence: The actual scenario is additionally binding for 3 intervals (intervals [14, 16, 18, 20, 22, 24, 25, 26, 28, 46]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked

  🟡 [MEDIUM] C9_RT_POI_export (sensitivity=0.551)
    Evidence: The actual scenario is additionally binding for 2 intervals (intervals [27, 35, 36, 37, 38, 39]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C9_RT_POI_export to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C1_DA_PV_balance (sensitivity=0.400)
    Evidence: Maximum dual change is 187.0, mean dual change is 61.3, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: f_PV_DA, bias=+0.06, MAE=0.06
    -> [Objective improvement] Introduce a robustness penalty related to C1_DA_PV_balance in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] f_PV_DA is systematically overestimated (bias +0.06); introduce an asymmetric margin in C1_DA_PV_balance to leave more buffer for overestimation

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 12696.4, mean dual change is 12696.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 12696.4, mean dual change is 12696.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 12696.4, mean dual change is 12696.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 12696.4, mean dual change is 12696.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 12696.4, mean dual change is 12696.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 6726.0, mean dual change is 6726.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 6712.5, mean dual change is 6712.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 2241.2, mean dual change is 2241.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 2241.2, mean dual change is 2241.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 2038.4, mean dual change is 2038.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 2038.4, mean dual change is 2038.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 2038.4, mean dual change is 2038.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 12696.4, mean dual change is 12696.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 2038.4, mean dual change is 2038.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 2038.4, mean dual change is 2038.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 2038.4, mean dual change is 2038.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 7795.1, mean dual change is 7795.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 12696.4, mean dual change is 12696.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 12696.4, mean dual change is 12696.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 12696.4, mean dual change is 12696.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 12696.4, mean dual change is 12696.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 12696.4, mean dual change is 12696.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 12696.4, mean dual change is 12696.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 12696.4, mean dual change is 12696.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 7168.5, mean dual change is 7168.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 7168.5, mean dual change is 7168.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 7168.5, mean dual change is 7168.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 7168.5, mean dual change is 7168.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 6803.1, mean dual change is 6803.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 6803.1, mean dual change is 6803.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 6803.1, mean dual change is 6803.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 6803.1, mean dual change is 6803.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 6803.1, mean dual change is 6803.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 6803.1, mean dual change is 6803.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 6803.1, mean dual change is 6803.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 6803.1, mean dual change is 6803.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 7168.5, mean dual change is 7168.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 6803.1, mean dual change is 6803.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 6803.1, mean dual change is 6803.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 6803.1, mean dual change is 6803.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 6803.1, mean dual change is 6803.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 6803.1, mean dual change is 6803.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 6803.1, mean dual change is 6803.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 6803.1, mean dual change is 6803.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 5701.3, mean dual change is 5701.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 5701.3, mean dual change is 5701.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 5701.3, mean dual change is 5701.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 7168.5, mean dual change is 7168.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 5701.3, mean dual change is 5701.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 5701.3, mean dual change is 5701.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 5701.3, mean dual change is 5701.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 5701.3, mean dual change is 5701.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 5701.3, mean dual change is 5701.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 5701.3, mean dual change is 5701.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 5701.3, mean dual change is 5701.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 5701.3, mean dual change is 5701.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 5701.3, mean dual change is 5701.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 5701.3, mean dual change is 5701.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 7168.5, mean dual change is 7168.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 5701.3, mean dual change is 5701.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 5701.3, mean dual change is 5701.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 5701.3, mean dual change is 5701.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 5701.3, mean dual change is 5701.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 5701.3, mean dual change is 5701.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 13171.0, mean dual change is 13171.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 13171.0, mean dual change is 13171.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_47 (sensitivity=0.400)
    Evidence: Maximum dual change is 13171.0, mean dual change is 13171.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_47 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 7168.5, mean dual change is 7168.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 7168.5, mean dual change is 7168.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 7168.5, mean dual change is 7168.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 7168.5, mean dual change is 7168.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 7168.5, mean dual change is 7168.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C10_RT_POI_import (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [6, 9, 20]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C10_RT_POI_import to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C9_DA_POI_import (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [4, 9, 10]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C9_DA_POI_import to prevent forecast error from causing the constraint to be overlooked

[Overall Diagnosis]
  Highly sensitive constraints: ['C3_DA_dis_limit', 'C4_RT_dis_ramp_up', 'C3_RT_ch_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+83.86) and is the main trigger of constraint sensitivity

[Top 150 Constraint Attribution Report Across Remaining Periods]
  Aggregated from 4 remaining periods; showing top 87 of 87 constraints by average sensitivity.

  [1] C4_DA_ch_limit
    Average sensitivity: 0.886 | Max sensitivity: 1.000 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=93.957, dual_mean=13.686, binding=9.500, slack_max_ratio=50000000.000, slack_mean_ratio=22732064.666
    Priority counts: HIGH=4, MEDIUM=0, LOW=0
    Representative diagnosis: Maximum dual change is 118.5, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 11 more intervals than the actual scenario; Additional binding intervals: [5, 6, 8, 9, 10, 12, 13, 16, 21, 22, 23]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately; High-priority improvement item
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [2] C8_DA_POI_export
    Average sensitivity: 0.775 | Max sensitivity: 0.820 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=169.016, dual_mean=17.454, binding=1.250, slack_max_ratio=53761176.955, slack_mean_ratio=3316941.955
    Priority counts: HIGH=3, MEDIUM=1, LOW=0
    Representative diagnosis: Maximum dual change is 106.2, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 2 more intervals than the actual scenario; Additional binding intervals: [13, 16]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately; High-priority improvement item
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [3] C3_DA_dis_limit
    Average sensitivity: 0.734 | Max sensitivity: 1.000 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=96.263, dual_mean=12.980, binding=1.750, slack_max_ratio=37919090.214, slack_mean_ratio=4530870.868
    Priority counts: HIGH=2, MEDIUM=2, LOW=0
    Representative diagnosis: Maximum dual change is 145.1, indicating that forecast error materially changed the marginal value of this constraint; The actual scenario is binding for 5 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin; High-priority improvement item
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [4] C4_RT_dis_ramp_up
    Average sensitivity: 0.674 | Max sensitivity: 0.709 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=18.453, dual_mean=1.342, binding=6.250, slack_max_ratio=55909525.000, slack_mean_ratio=5701365.751
    Priority counts: HIGH=1, MEDIUM=3, LOW=0
    Representative diagnosis: The forecast scenario is binding for 5 more intervals than the actual scenario; Additional binding intervals: [3, 8, 18, 21, 32, 37, 40, 43]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [5] C5_RT_ch_ramp_up
    Average sensitivity: 0.674 | Max sensitivity: 0.791 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=22.161, dual_mean=1.365, binding=5.000, slack_max_ratio=42941176.471, slack_mean_ratio=4569515.445
    Priority counts: HIGH=1, MEDIUM=3, LOW=0
    Representative diagnosis: The forecast scenario is binding for 5 more intervals than the actual scenario; Additional binding intervals: [2, 5, 9, 11, 23, 29, 36]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [6] C3_RT_ch_limit
    Average sensitivity: 0.660 | Max sensitivity: 0.730 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=30.032, dual_mean=2.324, binding=9.500, slack_max_ratio=50000000.000, slack_mean_ratio=13295795.472
    Priority counts: HIGH=2, MEDIUM=2, LOW=0
    Representative diagnosis: The forecast scenario is binding for 7 more intervals than the actual scenario; Additional binding intervals: [4, 6, 7, 9, 16, 30, 31, 32, 33, 42, 43, 44, 46, 47]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately; High-priority improvement item
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [7] C2_RT_dis_limit
    Average sensitivity: 0.649 | Max sensitivity: 0.712 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=27.278, dual_mean=2.174, binding=7.000, slack_max_ratio=40307537.500, slack_mean_ratio=2955448.336
    Priority counts: HIGH=1, MEDIUM=3, LOW=0
    Representative diagnosis: The actual scenario is binding for 8 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [8] C5_RT_ch_ramp_down
    Average sensitivity: 0.623 | Max sensitivity: 0.667 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=13.323, dual_mean=0.692, binding=5.500, slack_max_ratio=42500000.000, slack_mean_ratio=4906815.737
    Priority counts: HIGH=0, MEDIUM=4, LOW=0
    Representative diagnosis: The forecast scenario is binding for 4 more intervals than the actual scenario; Additional binding intervals: [0, 3, 8, 13, 18, 32, 37]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [9] C4_RT_dis_ramp_down
    Average sensitivity: 0.612 | Max sensitivity: 0.727 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=18.085, dual_mean=0.721, binding=4.250, slack_max_ratio=45000000.000, slack_mean_ratio=4521277.393
    Priority counts: HIGH=1, MEDIUM=3, LOW=0
    Representative diagnosis: The forecast scenario is binding for 5 more intervals than the actual scenario; Additional binding intervals: [4, 9, 20, 22, 36, 38, 42, 46]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [10] C9_DA_POI_import
    Average sensitivity: 0.465 | Max sensitivity: 0.540 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=0.000, dual_mean=0.000, binding=2.750, slack_max_ratio=50000000.000, slack_mean_ratio=7115308.158
    Priority counts: HIGH=0, MEDIUM=4, LOW=0
    Representative diagnosis: The forecast scenario is binding for 2 more intervals than the actual scenario; Additional binding intervals: [5, 6, 9]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [11] C9_RT_POI_export
    Average sensitivity: 0.436 | Max sensitivity: 0.520 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=26.503, dual_mean=2.342, binding=0.500, slack_max_ratio=37703413.783, slack_mean_ratio=1443770.263
    Priority counts: HIGH=0, MEDIUM=3, LOW=1
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [12] C5_DA_SOC_dyn_0
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=4897.503, dual_mean=4897.503, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 5334.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [13] C5_DA_SOC_dyn_1
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=4897.503, dual_mean=4897.503, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 5334.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [14] C5_DA_SOC_dyn_10
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=6899.425, dual_mean=6899.425, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 13764.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [15] C5_DA_SOC_dyn_11
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=6899.425, dual_mean=6899.425, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 13764.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [16] C5_DA_SOC_dyn_12
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=7255.693, dual_mean=7255.693, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 13764.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [17] C5_DA_SOC_dyn_13
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=7556.405, dual_mean=7556.405, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 14967.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [18] C5_DA_SOC_dyn_14
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=7238.533, dual_mean=7238.533, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 14967.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [19] C5_DA_SOC_dyn_15
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=7238.533, dual_mean=7238.533, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 14967.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [20] C5_DA_SOC_dyn_16
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=7371.945, dual_mean=7371.945, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 14967.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [21] C5_DA_SOC_dyn_17
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=6781.189, dual_mean=6781.189, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 12604.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [22] C5_DA_SOC_dyn_18
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=9854.436, dual_mean=9854.436, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 24897.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [23] C5_DA_SOC_dyn_19
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=9854.436, dual_mean=9854.436, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 24897.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [24] C5_DA_SOC_dyn_2
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3419.951, dual_mean=3419.951, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 5334.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [25] C5_DA_SOC_dyn_20
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=9402.046, dual_mean=9402.046, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 24897.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [26] C5_DA_SOC_dyn_21
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=11687.571, dual_mean=11687.571, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 34039.4, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [27] C5_DA_SOC_dyn_22
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=10907.483, dual_mean=10907.483, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 29117.1, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [28] C5_DA_SOC_dyn_3
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3419.951, dual_mean=3419.951, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 5334.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [29] C5_DA_SOC_dyn_4
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3419.951, dual_mean=3419.951, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 5334.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [30] C5_DA_SOC_dyn_5
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3419.951, dual_mean=3419.951, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 5334.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [31] C5_DA_SOC_dyn_6
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=4595.495, dual_mean=4595.495, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 5334.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [32] C5_DA_SOC_dyn_7
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=4791.817, dual_mean=4791.817, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 5334.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [33] C5_DA_SOC_dyn_8
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=5655.069, dual_mean=5655.069, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8787.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [34] C5_DA_SOC_dyn_9
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=5655.069, dual_mean=5655.069, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8787.0, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [35] C6_RT_SOC_dyn_0
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=2576.089, dual_mean=2576.089, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 3604.4, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [36] C6_RT_SOC_dyn_1
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=2576.089, dual_mean=2576.089, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 3604.4, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [37] C6_RT_SOC_dyn_10
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3198.426, dual_mean=3198.426, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 2903.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [38] C6_RT_SOC_dyn_11
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3198.426, dual_mean=3198.426, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 2903.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [39] C6_RT_SOC_dyn_12
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3198.426, dual_mean=3198.426, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 2903.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [40] C6_RT_SOC_dyn_13
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3198.426, dual_mean=3198.426, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 2903.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [41] C6_RT_SOC_dyn_14
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3587.591, dual_mean=3587.591, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 2903.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [42] C6_RT_SOC_dyn_15
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3587.591, dual_mean=3587.591, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 2903.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [43] C6_RT_SOC_dyn_16
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3184.281, dual_mean=3184.281, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 2903.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [44] C6_RT_SOC_dyn_17
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3184.281, dual_mean=3184.281, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 2903.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [45] C6_RT_SOC_dyn_18
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3184.281, dual_mean=3184.281, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 2903.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [46] C6_RT_SOC_dyn_19
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=4229.492, dual_mean=4229.492, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 6165.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [47] C6_RT_SOC_dyn_2
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=2576.089, dual_mean=2576.089, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 3604.4, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [48] C6_RT_SOC_dyn_20
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=4229.492, dual_mean=4229.492, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 6165.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [49] C6_RT_SOC_dyn_21
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=4229.492, dual_mean=4229.492, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 6165.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [50] C6_RT_SOC_dyn_22
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=4229.492, dual_mean=4229.492, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 6165.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [51] C6_RT_SOC_dyn_23
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=4229.492, dual_mean=4229.492, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 6165.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [52] C6_RT_SOC_dyn_24
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=4229.492, dual_mean=4229.492, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 6165.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [53] C6_RT_SOC_dyn_25
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=4229.492, dual_mean=4229.492, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 6165.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [54] C6_RT_SOC_dyn_26
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=4229.492, dual_mean=4229.492, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 6165.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [55] C6_RT_SOC_dyn_27
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=4229.492, dual_mean=4229.492, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 6165.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [56] C6_RT_SOC_dyn_28
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=4229.492, dual_mean=4229.492, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 6165.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [57] C6_RT_SOC_dyn_29
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=4229.492, dual_mean=4229.492, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 6165.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [58] C6_RT_SOC_dyn_3
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3611.264, dual_mean=3611.264, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 4554.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [59] C6_RT_SOC_dyn_30
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=4229.492, dual_mean=4229.492, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 6165.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [60] C6_RT_SOC_dyn_31
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3861.086, dual_mean=3861.086, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 6165.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [61] C6_RT_SOC_dyn_32
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3861.086, dual_mean=3861.086, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 6165.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [62] C6_RT_SOC_dyn_33
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3911.488, dual_mean=3911.488, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 6367.4, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [63] C6_RT_SOC_dyn_34
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3627.905, dual_mean=3627.905, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 5233.1, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [64] C6_RT_SOC_dyn_35
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3627.905, dual_mean=3627.905, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 5233.1, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [65] C6_RT_SOC_dyn_36
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3627.905, dual_mean=3627.905, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 5233.1, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [66] C6_RT_SOC_dyn_37
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3627.905, dual_mean=3627.905, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 5233.1, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [67] C6_RT_SOC_dyn_38
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3627.905, dual_mean=3627.905, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 5233.1, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [68] C6_RT_SOC_dyn_39
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3627.905, dual_mean=3627.905, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 5233.1, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [69] C6_RT_SOC_dyn_4
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3611.264, dual_mean=3611.264, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 4554.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [70] C6_RT_SOC_dyn_40
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3627.905, dual_mean=3627.905, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 5233.1, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [71] C6_RT_SOC_dyn_41
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3627.905, dual_mean=3627.905, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 5233.1, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [72] C6_RT_SOC_dyn_42
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3837.774, dual_mean=3837.774, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 5233.1, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [73] C6_RT_SOC_dyn_43
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3837.774, dual_mean=3837.774, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 5233.1, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [74] C6_RT_SOC_dyn_44
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3837.774, dual_mean=3837.774, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 5233.1, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [75] C6_RT_SOC_dyn_45
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3798.727, dual_mean=3798.727, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 5233.1, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [76] C6_RT_SOC_dyn_46
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=7519.739, dual_mean=7519.739, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 12745.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [77] C6_RT_SOC_dyn_47
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=7030.100, dual_mean=7030.100, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 12745.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [78] C6_RT_SOC_dyn_5
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3198.426, dual_mean=3198.426, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 2903.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [79] C6_RT_SOC_dyn_6
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3198.426, dual_mean=3198.426, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 2903.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [80] C6_RT_SOC_dyn_7
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3198.426, dual_mean=3198.426, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 2903.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [81] C6_RT_SOC_dyn_8
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3198.426, dual_mean=3198.426, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 2903.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [82] C6_RT_SOC_dyn_9
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=3198.426, dual_mean=3198.426, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 2903.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [83] C10_RT_POI_import
    Average sensitivity: 0.360 | Max sensitivity: 0.480 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=0.000, dual_mean=0.000, binding=1.000, slack_max_ratio=56640337.751, slack_mean_ratio=2475981.199
    Priority counts: HIGH=0, MEDIUM=1, LOW=3
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [84] C1_DA_PV_balance
    Average sensitivity: 0.311 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=122.782, dual_mean=37.197, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 280.2, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [85] C5_DA_SOC_dyn_23
    Average sensitivity: 0.300 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=9531.810, dual_mean=9531.810, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 29117.1, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [86] C2_DA_PV_must_offer
    Average sensitivity: 0.149 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=56.726, dual_mean=4.017, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

  [87] C1_RT_PV_balance
    Average sensitivity: 0.130 | Max sensitivity: 0.166 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 77,656.63
    Average changes: dual_max=32.391, dual_mean=10.724, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250917', '20250918', '20250920', '20250919']

============================================================
