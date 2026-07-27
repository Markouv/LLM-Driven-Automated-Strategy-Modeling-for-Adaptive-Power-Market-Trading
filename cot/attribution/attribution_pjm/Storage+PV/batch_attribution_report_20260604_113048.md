
============================================================
Batch Attribution Analysis Report
============================================================

[Per-Period Objective Summary] (10 periods)
  20251011: objective_diff=-65,141.01, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_DA
  20251012: objective_diff=-73,854.61, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_DA
  20251013: objective_diff=-56,939.81, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_DA
  20251014: objective_diff=-92,492.50, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_DA
  20251015: objective_diff=-65,519.61, top_constraint=C3_DA_dis_limit, worst_forecast=lambda_DA
  20251016: objective_diff=-78,334.01, top_constraint=C8_DA_POI_export, worst_forecast=lambda_DA
  20251017: objective_diff=-63,965.17, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_DA
  20251018: objective_diff=-61,114.39, top_constraint=C4_RT_dis_ramp_down, worst_forecast=lambda_DA
  20251019: objective_diff=-73,918.17, top_constraint=C4_DA_ch_limit, worst_forecast=lambda_DA
  20251020: objective_diff=-59,400.58, top_constraint=C3_DA_dis_limit, worst_forecast=lambda_DA

[Optimization Model Attribution Across Periods]

============================================================
Batch Attribution Summary
============================================================

[High-Frequency Sensitive Constraints Across Periods] (10 periods)

  C4_DA_ch_limit:
    Frequency: 10/10 (100.0%)
    Average sensitivity: 0.765
    Average dual change: 62.40
    Cumulative active-set change: 54 intervals

  C3_DA_dis_limit:
    Frequency: 10/10 (100.0%)
    Average sensitivity: 0.654
    Average dual change: 73.08
    Cumulative active-set change: 19 intervals

  C4_RT_dis_ramp_up:
    Frequency: 10/10 (100.0%)
    Average sensitivity: 0.666
    Average dual change: 17.95
    Cumulative active-set change: 66 intervals

  C2_RT_dis_limit:
    Frequency: 10/10 (100.0%)
    Average sensitivity: 0.684
    Average dual change: 22.39
    Cumulative active-set change: 96 intervals

  C3_RT_ch_limit:
    Frequency: 10/10 (100.0%)
    Average sensitivity: 0.649
    Average dual change: 18.19
    Cumulative active-set change: 122 intervals

[Objective Difference Statistics]
  Mean: -69067.99
  Standard deviation: 10743.81
  Max: -56939.81
  Min: -92492.50

[Batch Forecast Bias Summary]
  lambda_DA: avg_MAE=49.26, avg_RMSE=62.07, avg_MBE=+37.18, normal_ratio=0.60, heavy_tail_ratio=0.80, worst_grade=INVALID
  lambda_RT: avg_MAE=19.49, avg_RMSE=24.47, avg_MBE=+5.07, normal_ratio=0.70, heavy_tail_ratio=0.70, worst_grade=INVALID
  f_PV_DA: avg_MAE=0.02, avg_RMSE=0.04, avg_MBE=+0.01, normal_ratio=0.00, heavy_tail_ratio=0.90, worst_grade=INVALID
  f_PV_RT: avg_MAE=0.00, avg_RMSE=0.01, avg_MBE=-0.00, normal_ratio=0.00, heavy_tail_ratio=1.00, worst_grade=UNRELIABLE

[Pooled Forecast-vs-Actual Statistical Analysis Across All Periods]

[Forecast Error Statistics]
  f_PV_DA: MAE=0.02, bias=+0.01, MAPE=13.9%
  f_PV_RT: MAE=0.00, bias=-0.00, MAPE=2.9%
  lambda_DA: MAE=49.26, bias=+37.18, MAPE=119.7%
  lambda_RT: MAE=19.49, bias=+5.07, MAPE=53.8%

[Forecast-vs-Actual Bias Statistical Analysis]
  Features analyzed: 4
  Worst feature by RMSE: lambda_DA (RMSE=62.94)
  Non-normal features: ['f_PV_DA', 'f_PV_RT', 'lambda_DA', 'lambda_RT']
  Heavy-tail features: ['f_PV_DA', 'f_PV_RT', 'lambda_DA', 'lambda_RT']
  Unreliable features: ['f_PV_DA', 'lambda_DA', 'lambda_RT']
  Showing top 4 of 4 feature bias reports

  [Feature] lambda_DA
    Accuracy: MAE=49.26, RMSE=62.94, MAPE=119.69%, MBE=+37.18, R2=-33.382
    Distribution: std=50.79, skew=+0.76, kurtosis=+2.65, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-49.56, P50=34.98, P95=113.34, heavy_tail=True (extreme_ratio=8.75%)
    Temporal: serial_corr=True, trend=退化 (+20.72)
    Conditional: high_vol_mape=0.00%, calm_mape=119.69%, direction_acc=52.50%
    Usability: INVALID | The forecast is invalid and the arbitrage logic cannot be trusted. | Recommended action: Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.

  [Feature] lambda_RT
    Accuracy: MAE=19.49, RMSE=24.57, MAPE=53.81%, MBE=+5.07, R2=0.265
    Distribution: std=24.04, skew=-0.49, kurtosis=+0.42, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-39.99, P50=7.01, P95=41.18, heavy_tail=True (extreme_ratio=5.42%)
    Temporal: serial_corr=False, trend=稳定 (+0.12)
    Conditional: high_vol_mape=0.00%, calm_mape=53.81%, direction_acc=62.92%
    Usability: INVALID | The forecast is invalid and the arbitrage logic cannot be trusted. | Recommended action: Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.

  [Feature] f_PV_DA
    Accuracy: MAE=0.02, RMSE=0.04, MAPE=29.17%, MBE=+0.01, R2=0.958
    Distribution: std=0.03, skew=+1.55, kurtosis=+3.28, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-0.02, P50=0.00, P95=0.08, heavy_tail=True (extreme_ratio=9.17%)
    Temporal: serial_corr=True, trend=改善 (-10.05)
    Conditional: high_vol_mape=0.00%, calm_mape=13.86%, direction_acc=97.92%
    Usability: INVALID | The forecast is invalid, so constraint thresholds cannot be built reliably. | Recommended action: Switch to robust or interval-based constraints.

  [Feature] f_PV_RT
    Accuracy: MAE=0.00, RMSE=0.01, MAPE=5.82%, MBE=-0.00, R2=0.999
    Distribution: std=0.01, skew=-0.29, kurtosis=+10.03, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-0.01, P50=0.00, P95=0.01, heavy_tail=True (extreme_ratio=7.29%)
    Temporal: serial_corr=False, trend=改善 (-3.53)
    Conditional: high_vol_mape=0.00%, calm_mape=2.88%, direction_acc=99.58%
    Usability: RELIABLE | Forecast accuracy satisfies the requirement for a constraint threshold baseline. | Recommended action: Can be used directly to build constraints.

[Batch Summary Rows]

  Period: 20251011
    objective_pred: 81810.4
    objective_true: 16669.3
    objective_diff: -65141
    objective_diff_pct: -79.62
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 9
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 0.877
    total_binding_change: 74
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 37.79
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit', 'C3_DA_dis_limit']; these constraints materially affect decisions under forecast error; lambda_RT has the largest systematic bias (-11.12) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 0.876895
    top1_binding_change: 10
    top1_dual_max_change: 69.2238
    top2_constraint: C3_DA_dis_limit
    top2_sensitivity: 0.79632
    top2_binding_change: -4
    top2_dual_max_change: 64.0801
    top3_constraint: C4_RT_dis_ramp_up
    top3_sensitivity: 0.69405
    top3_binding_change: 6
    top3_dual_max_change: 23.5124

  Period: 20251012
    objective_pred: 87367.9
    objective_true: 13513.3
    objective_diff: -73854.6
    objective_diff_pct: -84.53
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 7
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 0.804
    total_binding_change: 86
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 48.84
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit', 'C3_DA_dis_limit', 'C4_RT_dis_ramp_down']; these constraints materially affect decisions under forecast error; lambda_RT has the largest systematic bias (-11.80) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 0.803727
    top1_binding_change: 8
    top1_dual_max_change: 50.9318
    top2_constraint: C3_DA_dis_limit
    top2_sensitivity: 0.76
    top2_binding_change: -1
    top2_dual_max_change: 180.807
    top3_constraint: C4_RT_dis_ramp_down
    top3_sensitivity: 0.73754
    top3_binding_change: 9
    top3_dual_max_change: 34.385

  Period: 20251013
    objective_pred: 75495.1
    objective_true: 18555.2
    objective_diff: -56939.8
    objective_diff_pct: -75.42
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 7
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 0.814
    total_binding_change: 80
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 38.38
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit', 'C3_DA_dis_limit', 'C3_RT_ch_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+30.48) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 0.814135
    top1_binding_change: 10
    top1_dual_max_change: 53.5337
    top2_constraint: C3_DA_dis_limit
    top2_sensitivity: 0.76
    top2_binding_change: -1
    top2_dual_max_change: 149.095
    top3_constraint: C3_RT_ch_limit
    top3_sensitivity: 0.70384
    top3_binding_change: 20
    top3_dual_max_change: 25.96

  Period: 20251014
    objective_pred: 119309
    objective_true: 26816.8
    objective_diff: -92492.5
    objective_diff_pct: -77.52
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 8
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 1
    total_binding_change: 54
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 61.64
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit', 'C8_DA_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+48.76) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 1
    top1_binding_change: 6
    top1_dual_max_change: 111.228
    top2_constraint: C8_DA_POI_export
    top2_sensitivity: 0.88
    top2_binding_change: 3
    top2_dual_max_change: 166.269
    top3_constraint: C3_DA_dis_limit
    top3_sensitivity: 0.69764
    top3_binding_change: -4
    top3_dual_max_change: 39.41

  Period: 20251015
    objective_pred: 94353
    objective_true: 28833.4
    objective_diff: -65519.6
    objective_diff_pct: -69.44
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 8
    top_sensitive_constraint: C3_DA_dis_limit
    top_sensitivity_score: 0.822
    total_binding_change: 53
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 50.08
    overall_diagnosis: Highly sensitive constraints: ['C3_DA_dis_limit', 'C8_DA_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+50.08) and is the main trigger of constraint sensitivity
    top1_constraint: C3_DA_dis_limit
    top1_sensitivity: 0.822048
    top1_binding_change: -3
    top1_dual_max_change: 85.5121
    top2_constraint: C8_DA_POI_export
    top2_sensitivity: 0.778154
    top2_binding_change: 2
    top2_dual_max_change: 89.5385
    top3_constraint: C3_RT_ch_limit
    top3_sensitivity: 0.689327
    top3_binding_change: 10
    top3_dual_max_change: 22.3317

  Period: 20251016
    objective_pred: 113209
    objective_true: 34875.4
    objective_diff: -78334
    objective_diff_pct: -69.19
    n_high_sensitivity_constraints: 3
    n_medium_sensitivity_constraints: 7
    top_sensitive_constraint: C8_DA_POI_export
    top_sensitivity_score: 0.76
    total_binding_change: 34
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 54.7
    overall_diagnosis: Highly sensitive constraints: ['C8_DA_POI_export', 'C4_RT_dis_ramp_down', 'C2_RT_dis_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+53.79) and is the main trigger of constraint sensitivity
    top1_constraint: C8_DA_POI_export
    top1_sensitivity: 0.76
    top1_binding_change: -1
    top1_dual_max_change: 182.794
    top2_constraint: C4_RT_dis_ramp_down
    top2_sensitivity: 0.735759
    top2_binding_change: 7
    top2_dual_max_change: 33.9396
    top3_constraint: C2_RT_dis_limit
    top3_sensitivity: 0.712195
    top3_binding_change: -7
    top3_dual_max_change: 28.0487

  Period: 20251017
    objective_pred: 96868.9
    objective_true: 32903.7
    objective_diff: -63965.2
    objective_diff_pct: -66.03
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 10
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 0.76
    total_binding_change: 38
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 54.47
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+45.13) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 104.443
    top2_constraint: C3_RT_ch_limit
    top2_sensitivity: 0.698162
    top2_binding_change: 7
    top2_dual_max_change: 24.5406
    top3_constraint: C2_RT_dis_limit
    top3_sensitivity: 0.68806
    top3_binding_change: -8
    top3_dual_max_change: 22.015

  Period: 20251018
    objective_pred: 85805.3
    objective_true: 24690.9
    objective_diff: -61114.4
    objective_diff_pct: -71.22
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 10
    top_sensitive_constraint: C4_RT_dis_ramp_down
    top_sensitivity_score: 0.652
    total_binding_change: 39
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 44.43
    overall_diagnosis: lambda_DA has the largest systematic bias (+42.52) and is the main trigger of constraint sensitivity
    top1_constraint: C4_RT_dis_ramp_down
    top1_sensitivity: 0.652325
    top1_binding_change: 5
    top1_dual_max_change: 13.0812
    top2_constraint: C4_RT_dis_ramp_up
    top2_sensitivity: 0.648625
    top2_binding_change: 7
    top2_dual_max_change: 12.1561
    top3_constraint: C3_RT_ch_limit
    top3_sensitivity: 0.636799
    top3_binding_change: 10
    top3_dual_max_change: 9.1997

  Period: 20251019
    objective_pred: 98334.5
    objective_true: 24416.3
    objective_diff: -73918.2
    objective_diff_pct: -75.17
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 9
    top_sensitive_constraint: C4_DA_ch_limit
    top_sensitivity_score: 0.87
    total_binding_change: 65
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 54.73
    overall_diagnosis: Highly sensitive constraints: ['C4_DA_ch_limit', 'C8_DA_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+47.25) and is the main trigger of constraint sensitivity
    top1_constraint: C4_DA_ch_limit
    top1_sensitivity: 0.869854
    top1_binding_change: 6
    top1_dual_max_change: 67.4636
    top2_constraint: C8_DA_POI_export
    top2_sensitivity: 0.76
    top2_binding_change: -1
    top2_dual_max_change: 138.63
    top3_constraint: C3_RT_ch_limit
    top3_sensitivity: 0.679651
    top3_binding_change: 16
    top3_dual_max_change: 19.9127

  Period: 20251020
    objective_pred: 102312
    objective_true: 42911.1
    objective_diff: -59400.6
    objective_diff_pct: -58.06
    n_high_sensitivity_constraints: 4
    n_medium_sensitivity_constraints: 7
    top_sensitive_constraint: C3_DA_dis_limit
    top_sensitivity_score: 0.786
    total_binding_change: 48
    worst_forecast_variable: lambda_DA
    worst_forecast_mae: 47.52
    overall_diagnosis: Highly sensitive constraints: ['C3_DA_dis_limit', 'C4_DA_ch_limit', 'C4_RT_dis_ramp_up']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+47.52) and is the main trigger of constraint sensitivity
    top1_constraint: C3_DA_dis_limit
    top1_sensitivity: 0.786407
    top1_binding_change: -4
    top1_dual_max_change: 61.6018
    top2_constraint: C4_DA_ch_limit
    top2_sensitivity: 0.757154
    top2_binding_change: 7
    top2_dual_max_change: 39.2886
    top3_constraint: C4_RT_dis_ramp_up
    top3_sensitivity: 0.728566
    top3_binding_change: 6
    top3_dual_max_change: 32.1416

[Detailed Attribution Reports for Top 6 Objective-Impact Periods]

------------------------------------------------------------
Detailed Attribution Report for Period 20251014 (|objective_diff|=92,492.50)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 119,309.32
  Actual scenario: 26,816.82
  Difference: -92,492.50 (-77.5%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C4_DA_ch_limit
      Sensitivity score: 1.000 | Priority: HIGH
      Dual change: max=111.23, mean=15.40
      Active-set change: +6 intervals
      Additional binding intervals in predicted scenario: [5, 9, 12, 13, 16, 21, 22, 23]
      Additional binding intervals in actual scenario: [1, 7]
      Diagnosis: Maximum dual change is 111.2, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 6 more intervals than the actual scenario; Additional binding intervals: [5, 9, 12, 13, 16, 21, 22, 23]

  [2] C8_DA_POI_export
      Sensitivity score: 0.880 | Priority: HIGH
      Dual change: max=166.27, mean=8.75
      Active-set change: +3 intervals
      Additional binding intervals in predicted scenario: [14, 15, 16]
      Diagnosis: Maximum dual change is 166.3, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 3 more intervals than the actual scenario; Additional binding intervals: [14, 15, 16]

  [3] C3_DA_dis_limit
      Sensitivity score: 0.698 | Priority: MEDIUM
      Dual change: max=39.41, mean=7.63
      Active-set change: -4 intervals
      Additional binding intervals in predicted scenario: [20]
      Additional binding intervals in actual scenario: [8, 14, 15, 16, 22]
      Diagnosis: The actual scenario is binding for 4 more intervals than the forecast scenario

  [4] C2_RT_dis_limit
      Sensitivity score: 0.689 | Priority: MEDIUM
      Dual change: max=22.24, mean=4.91
      Active-set change: -10 intervals
      Additional binding intervals in predicted scenario: [12, 14, 20, 35]
      Additional binding intervals in actual scenario: [2, 15, 16, 18, 19, 24, 26, 28, 29, 36, 41, 42, 44, 47]
      Diagnosis: The actual scenario is binding for 10 more intervals than the forecast scenario

  [5] C5_RT_ch_ramp_up
      Sensitivity score: 0.664 | Priority: MEDIUM
      Dual change: max=15.92, mean=0.79
      Active-set change: +5 intervals
      Additional binding intervals in predicted scenario: [0, 2, 8, 13, 16, 30, 42, 44]
      Additional binding intervals in actual scenario: [3, 25, 28]
      Diagnosis: The forecast scenario is binding for 5 more intervals than the actual scenario; Additional binding intervals: [0, 2, 8, 13, 16, 30, 42, 44]

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 20.83
    Dominant constraint: C1_DA_PV_balance (contribution 57.4%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 18.75
    Dominant constraint: C5_DA_SOC_dyn_21 (contribution 5.7%)

  SOC_DA:
    Maximum change: 0.79, mean change: 0.31
    Dominant constraint: C5_DA_SOC_dyn_21 (contribution 5.6%)

  P_PV_DA:
    Maximum change: 13.63, mean change: 2.77
    Dominant constraint: C1_DA_PV_balance (contribution 60.8%)

  P_PV2B_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.46
    Dominant constraint: C1_DA_PV_balance (contribution 56.6%)

  P_dis_RT:
    Maximum change: 50.00, mean change: 14.74
    Dominant constraint: C1_DA_PV_balance (contribution 46.9%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 10.37
    Dominant constraint: C1_DA_PV_balance (contribution 36.3%)

  SOC_RT:
    Maximum change: 0.54, mean change: 0.17
    Dominant constraint: C1_DA_PV_balance (contribution 38.0%)

  P_PV_RT:
    Maximum change: 50.60, mean change: 5.19
    Dominant constraint: C1_RT_PV_balance (contribution 58.1%)

  P_PV2B_RT:
    Maximum change: 50.00, mean change: 5.01
    Dominant constraint: C1_RT_PV_balance (contribution 59.5%)

  P_curt_RT:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  u_RT:
    Maximum change: 1.00, mean change: 0.35
    Dominant constraint: C1_DA_PV_balance (contribution 47.3%)

[Improvement Suggestions]
  Showing top 85 of 85 suggestions

  🔴 [HIGH] C4_DA_ch_limit (sensitivity=1.000)
    Evidence: The forecast scenario is additionally binding for 6 intervals (intervals [5, 9, 12, 13, 16, 21, 22, 23]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 111.2, mean dual change is 15.4, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+48.76, MAE=61.64
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C4_DA_ch_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +48.76); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for overestimation

  🔴 [HIGH] C8_DA_POI_export (sensitivity=0.880)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [14, 15, 16]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 166.3, mean dual change is 8.8, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+48.76, MAE=61.64
    -> [Relax] Relax the boundary of C8_DA_POI_export moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C8_DA_POI_export in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +48.76); introduce an asymmetric margin in C8_DA_POI_export to leave more buffer for overestimation

  🟡 [MEDIUM] C3_DA_dis_limit (sensitivity=0.698)
    Evidence: The actual scenario is additionally binding for 4 intervals (intervals [8, 14, 15, 16, 22]), indicating that forecast error hid the need for this constraint
    Evidence: Related forecast error: f_PV_RT, bias=-0.00, MAE=0.00
    -> [Tighten] Add a safety margin to C3_DA_dis_limit to prevent forecast error from causing the constraint to be overlooked
    -> [Asymmetric constraint] f_PV_RT is systematically underestimated (bias -0.00); introduce an asymmetric margin in C3_DA_dis_limit to leave more buffer for underestimation

  🟡 [MEDIUM] C2_RT_dis_limit (sensitivity=0.689)
    Evidence: The actual scenario is additionally binding for 10 intervals (intervals [2, 15, 16, 18, 19, 24, 26, 28, 29, 36, 41, 42, 44, 47]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.664)
    Evidence: The forecast scenario is additionally binding for 5 intervals (intervals [0, 2, 8, 13, 16, 30, 42, 44]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C3_RT_ch_limit (sensitivity=0.663)
    Evidence: The forecast scenario is additionally binding for 10 intervals (intervals [2, 21, 22, 23, 24, 25, 31, 32, 33, 34, 40, 41, 42, 44, 47]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=+8.17, MAE=18.60
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +8.17); introduce an asymmetric margin in C3_RT_ch_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C5_RT_ch_ramp_down (sensitivity=0.633)
    Evidence: The forecast scenario is additionally binding for 6 intervals (intervals [1, 6, 10, 14, 17, 31, 43, 45]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C4_RT_dis_ramp_up (sensitivity=0.630)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [14, 17, 19, 25, 27, 36, 39]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_DA, bias=+48.76, MAE=61.64
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +48.76); introduce an asymmetric margin in C4_RT_dis_ramp_up to leave more buffer for overestimation

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.528)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [16, 24, 26, 28, 38, 40]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C10_RT_POI_import (sensitivity=0.420)
    Evidence: The actual scenario is additionally binding for 2 intervals (intervals [7, 8]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C10_RT_POI_import to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C1_DA_PV_balance (sensitivity=0.400)
    Evidence: Maximum dual change is 112.8, mean dual change is 52.9, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+48.76, MAE=61.64
    -> [Objective improvement] Introduce a robustness penalty related to C1_DA_PV_balance in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +48.76); introduce an asymmetric margin in C1_DA_PV_balance to leave more buffer for overestimation

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 5884.3, mean dual change is 5884.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 5884.3, mean dual change is 5884.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 7501.9, mean dual change is 7501.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 7501.9, mean dual change is 7501.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 14787.2, mean dual change is 14787.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 14787.2, mean dual change is 14787.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 14787.2, mean dual change is 14787.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 14787.2, mean dual change is 14787.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 14787.2, mean dual change is 14787.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 14787.2, mean dual change is 14787.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 14787.2, mean dual change is 14787.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 14787.2, mean dual change is 14787.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 5884.3, mean dual change is 5884.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 14787.2, mean dual change is 14787.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 24703.7, mean dual change is 24703.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 24703.7, mean dual change is 24703.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 24703.7, mean dual change is 24703.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 5884.3, mean dual change is 5884.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 5884.3, mean dual change is 5884.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 5884.3, mean dual change is 5884.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 5884.3, mean dual change is 5884.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 4037.6, mean dual change is 4037.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 7501.9, mean dual change is 7501.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 7501.9, mean dual change is 7501.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 4283.6, mean dual change is 4283.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 4283.6, mean dual change is 4283.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 2375.3, mean dual change is 2375.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 2375.3, mean dual change is 2375.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 2375.3, mean dual change is 2375.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 2375.3, mean dual change is 2375.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 2375.3, mean dual change is 2375.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 2375.3, mean dual change is 2375.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 2375.3, mean dual change is 2375.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 2375.3, mean dual change is 2375.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 2375.3, mean dual change is 2375.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 2375.3, mean dual change is 2375.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 4283.6, mean dual change is 4283.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 2375.3, mean dual change is 2375.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 2452.5, mean dual change is 2452.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 2452.5, mean dual change is 2452.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 2452.5, mean dual change is 2452.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 2452.5, mean dual change is 2452.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 847.9, mean dual change is 847.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 847.9, mean dual change is 847.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 847.9, mean dual change is 847.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 847.9, mean dual change is 847.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 847.9, mean dual change is 847.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 2375.3, mean dual change is 2375.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 847.9, mean dual change is 847.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 847.9, mean dual change is 847.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 847.9, mean dual change is 847.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 847.9, mean dual change is 847.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 847.9, mean dual change is 847.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 847.9, mean dual change is 847.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 847.9, mean dual change is 847.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 847.9, mean dual change is 847.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 847.9, mean dual change is 847.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 847.9, mean dual change is 847.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 2375.3, mean dual change is 2375.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 9761.6, mean dual change is 9761.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 9761.6, mean dual change is 9761.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 9761.6, mean dual change is 9761.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 9631.4, mean dual change is 9631.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 9631.4, mean dual change is 9631.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 6994.7, mean dual change is 6994.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 6994.7, mean dual change is 6994.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_47 (sensitivity=0.400)
    Evidence: Maximum dual change is 6994.7, mean dual change is 6994.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_47 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 2375.3, mean dual change is 2375.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 2375.3, mean dual change is 2375.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 2375.3, mean dual change is 2375.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 2375.3, mean dual change is 2375.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 2375.3, mean dual change is 2375.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C9_DA_POI_import (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [5, 9]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C9_DA_POI_import moderately to leave buffer against forecast error

  🟢 [LOW] C9_RT_POI_export (sensitivity=0.300)

[Overall Diagnosis]
  Highly sensitive constraints: ['C4_DA_ch_limit', 'C8_DA_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+48.76) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20251016 (|objective_diff|=78,334.01)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 113,209.40
  Actual scenario: 34,875.39
  Difference: -78,334.01 (-69.2%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C8_DA_POI_export
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=182.79, mean=11.56
      Active-set change: -1 intervals
      Additional binding intervals in predicted scenario: [14]
      Additional binding intervals in actual scenario: [16, 17]
      Diagnosis: Maximum dual change is 182.8, indicating that forecast error materially changed the marginal value of this constraint; The actual scenario is binding for 1 more intervals than the forecast scenario

  [2] C4_RT_dis_ramp_down
      Sensitivity score: 0.736 | Priority: HIGH
      Dual change: max=33.94, mean=1.45
      Active-set change: +7 intervals
      Additional binding intervals in predicted scenario: [10, 12, 16, 21, 24, 38, 41, 46]
      Additional binding intervals in actual scenario: [17]
      Diagnosis: The forecast scenario is binding for 7 more intervals than the actual scenario; Additional binding intervals: [10, 12, 16, 21, 24, 38, 41, 46]

  [3] C2_RT_dis_limit
      Sensitivity score: 0.712 | Priority: HIGH
      Dual change: max=28.05, mean=2.35
      Active-set change: -7 intervals
      Additional binding intervals in predicted scenario: [13, 35, 39, 44]
      Additional binding intervals in actual scenario: [10, 12, 15, 19, 21, 24, 40, 41, 43, 46, 47]
      Diagnosis: The actual scenario is binding for 7 more intervals than the forecast scenario

  [4] C4_RT_dis_ramp_up
      Sensitivity score: 0.645 | Priority: MEDIUM
      Dual change: max=11.18, mean=0.81
      Active-set change: +7 intervals
      Additional binding intervals in predicted scenario: [9, 11, 15, 19, 23, 39, 42, 44]
      Additional binding intervals in actual scenario: [12]
      Diagnosis: The forecast scenario is binding for 7 more intervals than the actual scenario; Additional binding intervals: [9, 11, 15, 19, 23, 39, 42, 44]

  [5] C9_RT_POI_export
      Sensitivity score: 0.558 | Priority: MEDIUM
      Dual change: max=19.52, mean=1.52
      Active-set change: -3 intervals
      Additional binding intervals in actual scenario: [35, 38, 39]
      Diagnosis: The actual scenario is binding for 3 more intervals than the forecast scenario

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 12.34
    Dominant constraint: C1_DA_PV_balance (contribution 54.9%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 18.46
    Dominant constraint: C1_DA_PV_balance (contribution 60.3%)

  SOC_DA:
    Maximum change: 0.65, mean change: 0.28
    Dominant constraint: C1_DA_PV_balance (contribution 55.4%)

  P_PV_DA:
    Maximum change: 50.72, mean change: 6.98
    Dominant constraint: C1_DA_PV_balance (contribution 33.4%)

  P_PV2B_DA:
    Maximum change: 50.00, mean change: 4.42
    Dominant constraint: C4_DA_ch_limit (contribution 36.9%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C8_DA_POI_export (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.38
    Dominant constraint: C1_DA_PV_balance (contribution 53.4%)

  P_dis_RT:
    Maximum change: 50.00, mean change: 11.51
    Dominant constraint: C1_DA_PV_balance (contribution 39.0%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 15.45
    Dominant constraint: C5_DA_SOC_dyn_23 (contribution 5.6%)

  SOC_RT:
    Maximum change: 0.61, mean change: 0.28
    Dominant constraint: C5_DA_SOC_dyn_23 (contribution 5.5%)

  P_PV_RT:
    Maximum change: 52.14, mean change: 4.15
    Dominant constraint: C1_RT_PV_balance (contribution 41.7%)

  P_PV2B_RT:
    Maximum change: 50.00, mean change: 3.51
    Dominant constraint: C1_RT_PV_balance (contribution 40.3%)

  P_curt_RT:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C8_DA_POI_export (contribution 0.0%)

  u_RT:
    Maximum change: 1.00, mean change: 0.29
    Dominant constraint: C1_DA_PV_balance (contribution 41.9%)

[Improvement Suggestions]
  Showing top 85 of 85 suggestions

  🔴 [HIGH] C8_DA_POI_export (sensitivity=0.760)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [16, 17]), indicating that forecast error hid the need for this constraint
    Evidence: Maximum dual change is 182.8, mean dual change is 11.6, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+53.79, MAE=54.70
    -> [Tighten] Add a safety margin to C8_DA_POI_export to prevent forecast error from causing the constraint to be overlooked
    -> [Objective improvement] Introduce a robustness penalty related to C8_DA_POI_export in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +53.79); introduce an asymmetric margin in C8_DA_POI_export to leave more buffer for overestimation

  🔴 [HIGH] C4_RT_dis_ramp_down (sensitivity=0.736)
    Evidence: The forecast scenario is additionally binding for 7 intervals (intervals [10, 12, 16, 21, 24, 38, 41, 46]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error

  🔴 [HIGH] C2_RT_dis_limit (sensitivity=0.712)
    Evidence: The actual scenario is additionally binding for 7 intervals (intervals [10, 12, 15, 19, 21, 24, 40, 41, 43, 46, 47]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked

  🟡 [MEDIUM] C4_RT_dis_ramp_up (sensitivity=0.645)
    Evidence: The forecast scenario is additionally binding for 7 intervals (intervals [9, 11, 15, 19, 23, 39, 42, 44]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=+12.36, MAE=19.58
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +12.36); introduce an asymmetric margin in C4_RT_dis_ramp_up to leave more buffer for overestimation

  🟡 [MEDIUM] C9_RT_POI_export (sensitivity=0.558)
    Evidence: The actual scenario is additionally binding for 3 intervals (intervals [35, 38, 39]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C9_RT_POI_export to prevent forecast error from causing the constraint to be overlooked

  🟡 [MEDIUM] C4_DA_ch_limit (sensitivity=0.517)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [2, 3, 6, 12, 18, 20]), indicating that forecast error hid the need for this constraint
    Evidence: Related forecast error: lambda_DA, bias=+53.79, MAE=54.70
    -> [Tighten] Add a safety margin to C4_DA_ch_limit to prevent forecast error from causing the constraint to be overlooked
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +53.79); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C5_RT_ch_ramp_down (sensitivity=0.511)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [4, 7, 9, 11, 14, 42, 44]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.479)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [6, 8, 10, 13, 41, 43]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C3_DA_dis_limit (sensitivity=0.416)

  🟡 [MEDIUM] C3_RT_ch_limit (sensitivity=0.414)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [6, 7, 8, 9, 13, 14, 26, 29, 31, 35, 42, 44]), indicating that forecast error hid the need for this constraint
    Evidence: Related forecast error: lambda_RT, bias=+12.36, MAE=19.58
    -> [Tighten] Add a safety margin to C3_RT_ch_limit to prevent forecast error from causing the constraint to be overlooked
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +12.36); introduce an asymmetric margin in C3_RT_ch_limit to leave more buffer for overestimation

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 8646.2, mean dual change is 8646.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 8646.2, mean dual change is 8646.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 8850.1, mean dual change is 8850.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 8850.1, mean dual change is 8850.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 8850.1, mean dual change is 8850.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 8850.1, mean dual change is 8850.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 8850.1, mean dual change is 8850.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 8850.1, mean dual change is 8850.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 8850.1, mean dual change is 8850.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 8765.4, mean dual change is 8765.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 8765.4, mean dual change is 8765.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 13553.9, mean dual change is 13553.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 8646.2, mean dual change is 8646.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 13553.9, mean dual change is 13553.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 13553.9, mean dual change is 13553.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 13553.9, mean dual change is 13553.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 21137.9, mean dual change is 21137.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 8646.2, mean dual change is 8646.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 8646.2, mean dual change is 8646.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 8646.2, mean dual change is 8646.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 8646.2, mean dual change is 8646.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 8646.2, mean dual change is 8646.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 8646.2, mean dual change is 8646.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 8850.1, mean dual change is 8850.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 10058.1, mean dual change is 10058.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_47 (sensitivity=0.400)
    Evidence: Maximum dual change is 10058.1, mean dual change is 10058.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_47 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 2567.5, mean dual change is 2567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C10_RT_POI_import (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [6, 7, 8, 9, 10]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C10_RT_POI_import to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C9_DA_POI_import (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [5, 8, 9]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C9_DA_POI_import moderately to leave buffer against forecast error

  🟢 [LOW] C1_DA_PV_balance (sensitivity=0.343)
    Evidence: Maximum dual change is 85.7, mean dual change is 43.5, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+53.79, MAE=54.70
    -> [Objective improvement] Introduce a robustness penalty related to C1_DA_PV_balance in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +53.79); introduce an asymmetric margin in C1_DA_PV_balance to leave more buffer for overestimation

[Overall Diagnosis]
  Highly sensitive constraints: ['C8_DA_POI_export', 'C4_RT_dis_ramp_down', 'C2_RT_dis_limit']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+53.79) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20251019 (|objective_diff|=73,918.17)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 98,334.51
  Actual scenario: 24,416.34
  Difference: -73,918.17 (-75.2%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C4_DA_ch_limit
      Sensitivity score: 0.870 | Priority: HIGH
      Dual change: max=67.46, mean=7.27
      Active-set change: +6 intervals
      Additional binding intervals in predicted scenario: [1, 2, 4, 5, 7, 14, 22]
      Additional binding intervals in actual scenario: [20]
      Diagnosis: Maximum dual change is 67.5, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 6 more intervals than the actual scenario; Additional binding intervals: [1, 2, 4, 5, 7, 14, 22]

  [2] C8_DA_POI_export
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=138.63, mean=9.99
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [18]
      Diagnosis: Maximum dual change is 138.6, indicating that forecast error materially changed the marginal value of this constraint; The actual scenario is binding for 1 more intervals than the forecast scenario

  [3] C3_RT_ch_limit
      Sensitivity score: 0.680 | Priority: MEDIUM
      Dual change: max=19.91, mean=2.48
      Active-set change: +16 intervals
      Additional binding intervals in predicted scenario: [3, 4, 6, 8, 9, 10, 12, 13, 14, 21, 23, 28, 29, 30, 31, 32, 44, 46]
      Additional binding intervals in actual scenario: [25, 27]
      Diagnosis: The forecast scenario is binding for 16 more intervals than the actual scenario; Additional binding intervals: [3, 4, 6, 8, 9, 10, 12, 13, 14, 21, 23, 28, 29, 30, 31, 32, 44, 46]

  [4] C2_RT_dis_limit
      Sensitivity score: 0.669 | Priority: MEDIUM
      Dual change: max=17.21, mean=2.26
      Active-set change: -11 intervals
      Additional binding intervals in predicted scenario: [35, 38, 41]
      Additional binding intervals in actual scenario: [6, 8, 10, 19, 21, 23, 26, 29, 30, 31, 39, 42, 44, 46]
      Diagnosis: The actual scenario is binding for 11 more intervals than the forecast scenario

  [5] C4_RT_dis_ramp_up
      Sensitivity score: 0.667 | Priority: MEDIUM
      Dual change: max=16.76, mean=1.19
      Active-set change: +7 intervals
      Additional binding intervals in predicted scenario: [5, 8, 18, 20, 22, 25, 35, 38]
      Additional binding intervals in actual scenario: [41]
      Diagnosis: The forecast scenario is binding for 7 more intervals than the actual scenario; Additional binding intervals: [5, 8, 18, 20, 22, 25, 35, 38]

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 12.98
    Dominant constraint: C1_DA_PV_balance (contribution 67.8%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 18.45
    Dominant constraint: C1_DA_PV_balance (contribution 54.0%)

  SOC_DA:
    Maximum change: 1.00, mean change: 0.42
    Dominant constraint: C1_DA_PV_balance (contribution 60.1%)

  P_PV_DA:
    Maximum change: 58.71, mean change: 4.56
    Dominant constraint: C1_DA_PV_balance (contribution 35.6%)

  P_PV2B_DA:
    Maximum change: 50.00, mean change: 2.08
    Dominant constraint: C4_DA_ch_limit (contribution 53.4%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.29
    Dominant constraint: C1_DA_PV_balance (contribution 66.2%)

  P_dis_RT:
    Maximum change: 50.00, mean change: 11.44
    Dominant constraint: C1_DA_PV_balance (contribution 39.3%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 11.79
    Dominant constraint: C1_DA_PV_balance (contribution 48.4%)

  SOC_RT:
    Maximum change: 0.45, mean change: 0.20
    Dominant constraint: C1_DA_PV_balance (contribution 44.6%)

  P_PV_RT:
    Maximum change: 49.85, mean change: 4.81
    Dominant constraint: C1_RT_PV_balance (contribution 32.3%)

  P_PV2B_RT:
    Maximum change: 50.00, mean change: 4.46
    Dominant constraint: C1_RT_PV_balance (contribution 31.3%)

  P_curt_RT:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  u_RT:
    Maximum change: 1.00, mean change: 0.31
    Dominant constraint: C1_DA_PV_balance (contribution 41.4%)

[Improvement Suggestions]
  Showing top 83 of 83 suggestions

  🔴 [HIGH] C4_DA_ch_limit (sensitivity=0.870)
    Evidence: The forecast scenario is additionally binding for 6 intervals (intervals [1, 2, 4, 5, 7, 14, 22]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 67.5, mean dual change is 7.3, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+47.25, MAE=54.73
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C4_DA_ch_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +47.25); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for overestimation

  🔴 [HIGH] C8_DA_POI_export (sensitivity=0.760)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [18]), indicating that forecast error hid the need for this constraint
    Evidence: Maximum dual change is 138.6, mean dual change is 10.0, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+47.25, MAE=54.73
    -> [Tighten] Add a safety margin to C8_DA_POI_export to prevent forecast error from causing the constraint to be overlooked
    -> [Objective improvement] Introduce a robustness penalty related to C8_DA_POI_export in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +47.25); introduce an asymmetric margin in C8_DA_POI_export to leave more buffer for overestimation

  🟡 [MEDIUM] C3_RT_ch_limit (sensitivity=0.680)
    Evidence: The forecast scenario is additionally binding for 16 intervals (intervals [3, 4, 6, 8, 9, 10, 12, 13, 14, 21, 23, 28, 29, 30, 31, 32, 44, 46]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=+7.29, MAE=17.97
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +7.29); introduce an asymmetric margin in C3_RT_ch_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C2_RT_dis_limit (sensitivity=0.669)
    Evidence: The actual scenario is additionally binding for 11 intervals (intervals [6, 8, 10, 19, 21, 23, 26, 29, 30, 31, 39, 42, 44, 46]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked

  🟡 [MEDIUM] C4_RT_dis_ramp_up (sensitivity=0.667)
    Evidence: The forecast scenario is additionally binding for 7 intervals (intervals [5, 8, 18, 20, 22, 25, 35, 38]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=+7.29, MAE=17.97
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +7.29); introduce an asymmetric margin in C4_RT_dis_ramp_up to leave more buffer for overestimation

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.662)
    Evidence: The forecast scenario is additionally binding for 7 intervals (intervals [6, 10, 19, 21, 23, 26, 37, 44]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_down (sensitivity=0.561)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [4, 7, 14, 18, 20, 22, 45]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.560)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [1, 6, 11, 19, 21, 44]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C10_RT_POI_import (sensitivity=0.540)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [3, 4, 12, 13, 14]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C10_RT_POI_import moderately to leave buffer against forecast error

  🟡 [MEDIUM] C9_DA_POI_import (sensitivity=0.540)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [1, 2, 4, 5]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C9_DA_POI_import moderately to leave buffer against forecast error

  🟡 [MEDIUM] C3_DA_dis_limit (sensitivity=0.456)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [18, 21]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_DA, bias=+47.25, MAE=54.73
    -> [Relax] Relax the boundary of C3_DA_dis_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +47.25); introduce an asymmetric margin in C3_DA_dis_limit to leave more buffer for overestimation

  🟢 [LOW] C1_DA_PV_balance (sensitivity=0.400)
    Evidence: Maximum dual change is 101.8, mean dual change is 44.7, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+47.25, MAE=54.73
    -> [Objective improvement] Introduce a robustness penalty related to C1_DA_PV_balance in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +47.25); introduce an asymmetric margin in C1_DA_PV_balance to leave more buffer for overestimation

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 7220.6, mean dual change is 7220.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 7220.6, mean dual change is 7220.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 10387.5, mean dual change is 10387.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 10670.2, mean dual change is 10670.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 10670.2, mean dual change is 10670.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 10670.2, mean dual change is 10670.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 10670.2, mean dual change is 10670.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 10670.2, mean dual change is 10670.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 10670.2, mean dual change is 10670.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 9110.3, mean dual change is 9110.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 9110.3, mean dual change is 9110.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 9110.3, mean dual change is 9110.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 7220.6, mean dual change is 7220.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 9110.3, mean dual change is 9110.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 9110.3, mean dual change is 9110.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 16473.1, mean dual change is 16473.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 7220.6, mean dual change is 7220.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 7220.6, mean dual change is 7220.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 7220.6, mean dual change is 7220.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 7220.6, mean dual change is 7220.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 10387.5, mean dual change is 10387.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 10387.5, mean dual change is 10387.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 10387.5, mean dual change is 10387.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 1239.6, mean dual change is 1239.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 1239.6, mean dual change is 1239.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 1239.6, mean dual change is 1239.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 1239.6, mean dual change is 1239.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 1239.6, mean dual change is 1239.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 1239.6, mean dual change is 1239.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 1239.6, mean dual change is 1239.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 1239.6, mean dual change is 1239.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 1239.6, mean dual change is 1239.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 1239.6, mean dual change is 1239.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 1239.6, mean dual change is 1239.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 8189.3, mean dual change is 8189.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 7433.1, mean dual change is 7433.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 7433.1, mean dual change is 7433.1, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 1707.4, mean dual change is 1707.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C9_RT_POI_export (sensitivity=0.384)
    Evidence: Related forecast error: lambda_RT, bias=+7.29, MAE=17.97
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +7.29); introduce an asymmetric margin in C9_RT_POI_export to leave more buffer for overestimation

[Overall Diagnosis]
  Highly sensitive constraints: ['C4_DA_ch_limit', 'C8_DA_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+47.25) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20251012 (|objective_diff|=73,854.61)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 87,367.95
  Actual scenario: 13,513.34
  Difference: -73,854.61 (-84.5%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C4_DA_ch_limit
      Sensitivity score: 0.804 | Priority: HIGH
      Dual change: max=50.93, mean=9.56
      Active-set change: +8 intervals
      Additional binding intervals in predicted scenario: [0, 1, 6, 8, 9, 11, 16, 21, 22, 23]
      Additional binding intervals in actual scenario: [18, 20]
      Diagnosis: Maximum dual change is 50.9, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 8 more intervals than the actual scenario; Additional binding intervals: [0, 1, 6, 8, 9, 11, 16, 21, 22, 23]

  [2] C3_DA_dis_limit
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=180.81, mean=30.39
      Active-set change: -1 intervals
      Additional binding intervals in predicted scenario: [20]
      Additional binding intervals in actual scenario: [1, 23]
      Diagnosis: Maximum dual change is 180.8, indicating that forecast error materially changed the marginal value of this constraint; The actual scenario is binding for 1 more intervals than the forecast scenario

  [3] C4_RT_dis_ramp_down
      Sensitivity score: 0.738 | Priority: HIGH
      Dual change: max=34.39, mean=1.18
      Active-set change: +9 intervals
      Additional binding intervals in predicted scenario: [11, 13, 21, 23, 26, 32, 36, 43, 45]
      Diagnosis: The forecast scenario is binding for 9 more intervals than the actual scenario; Additional binding intervals: [11, 13, 21, 23, 26, 32, 36, 43, 45]

  [4] C4_RT_dis_ramp_up
      Sensitivity score: 0.694 | Priority: MEDIUM
      Dual change: max=23.43, mean=1.47
      Active-set change: +9 intervals
      Additional binding intervals in predicted scenario: [9, 12, 20, 22, 25, 27, 38, 41, 44]
      Diagnosis: The forecast scenario is binding for 9 more intervals than the actual scenario; Additional binding intervals: [9, 12, 20, 22, 25, 27, 38, 41, 44]

  [5] C5_RT_ch_ramp_up
      Sensitivity score: 0.693 | Priority: MEDIUM
      Dual change: max=23.20, mean=2.72
      Active-set change: +10 intervals
      Additional binding intervals in predicted scenario: [0, 4, 11, 13, 15, 17, 21, 23, 26, 32, 36, 43]
      Additional binding intervals in actual scenario: [7, 18]
      Diagnosis: The forecast scenario is binding for 10 more intervals than the actual scenario; Additional binding intervals: [0, 4, 11, 13, 15, 17, 21, 23, 26, 32, 36, 43]

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 15.39
    Dominant constraint: C1_DA_PV_balance (contribution 43.7%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 15.41
    Dominant constraint: C5_DA_SOC_dyn_21 (contribution 7.2%)

  SOC_DA:
    Maximum change: 0.58, mean change: 0.16
    Dominant constraint: C5_DA_SOC_dyn_21 (contribution 7.1%)

  P_PV_DA:
    Maximum change: 12.13, mean change: 2.38
    Dominant constraint: C1_DA_PV_balance (contribution 42.9%)

  P_PV2B_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.33
    Dominant constraint: C1_DA_PV_balance (contribution 44.0%)

  P_dis_RT:
    Maximum change: 50.00, mean change: 13.45
    Dominant constraint: C1_DA_PV_balance (contribution 22.1%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 15.45
    Dominant constraint: C1_DA_PV_balance (contribution 42.8%)

  SOC_RT:
    Maximum change: 0.41, mean change: 0.16
    Dominant constraint: C1_DA_PV_balance (contribution 41.4%)

  P_PV_RT:
    Maximum change: 24.50, mean change: 2.50
    Dominant constraint: C1_RT_PV_balance (contribution 45.1%)

  P_PV2B_RT:
    Maximum change: 20.00, mean change: 2.20
    Dominant constraint: C1_RT_PV_balance (contribution 44.4%)

  P_curt_RT:
    Maximum change: 4.98, mean change: 0.20
    Dominant constraint: C1_RT_PV_balance (contribution 64.3%)

  u_RT:
    Maximum change: 1.00, mean change: 0.38
    Dominant constraint: C1_DA_PV_balance (contribution 28.2%)

[Improvement Suggestions]
  Showing top 78 of 78 suggestions

  🔴 [HIGH] C4_DA_ch_limit (sensitivity=0.804)
    Evidence: The forecast scenario is additionally binding for 8 intervals (intervals [0, 1, 6, 8, 9, 11, 16, 21, 22, 23]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 50.9, mean dual change is 9.6, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+11.62, MAE=48.84
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C4_DA_ch_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +11.62); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for overestimation

  🔴 [HIGH] C3_DA_dis_limit (sensitivity=0.760)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [1, 23]), indicating that forecast error hid the need for this constraint
    Evidence: Maximum dual change is 180.8, mean dual change is 30.4, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+11.62, MAE=48.84
    -> [Tighten] Add a safety margin to C3_DA_dis_limit to prevent forecast error from causing the constraint to be overlooked
    -> [Objective improvement] Introduce a robustness penalty related to C3_DA_dis_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +11.62); introduce an asymmetric margin in C3_DA_dis_limit to leave more buffer for overestimation

  🔴 [HIGH] C4_RT_dis_ramp_down (sensitivity=0.738)
    Evidence: The forecast scenario is additionally binding for 9 intervals (intervals [11, 13, 21, 23, 26, 32, 36, 43, 45]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C4_RT_dis_ramp_up (sensitivity=0.694)
    Evidence: The forecast scenario is additionally binding for 9 intervals (intervals [9, 12, 20, 22, 25, 27, 38, 41, 44]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.693)
    Evidence: The forecast scenario is additionally binding for 10 intervals (intervals [0, 4, 11, 13, 15, 17, 21, 23, 26, 32, 36, 43]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=-11.80, MAE=21.72
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically underestimated (bias -11.80); introduce an asymmetric margin in C5_RT_ch_ramp_up to leave more buffer for underestimation

  🟡 [MEDIUM] C2_RT_dis_limit (sensitivity=0.679)
    Evidence: The actual scenario is additionally binding for 15 intervals (intervals [3, 4, 10, 11, 13, 21, 23, 26, 28, 32, 36, 38, 41, 43, 45]), indicating that forecast error hid the need for this constraint
    Evidence: Related forecast error: lambda_DA, bias=+11.62, MAE=48.84
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +11.62); introduce an asymmetric margin in C2_RT_dis_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C3_RT_ch_limit (sensitivity=0.658)
    Evidence: The forecast scenario is additionally binding for 20 intervals (intervals [3, 4, 6, 7, 8, 10, 11, 13, 16, 18, 23, 26, 27, 28, 29, 30, 31, 32, 33, 41, 42, 43, 45]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_down (sensitivity=0.628)
    Evidence: The forecast scenario is additionally binding for 9 intervals (intervals [1, 12, 16, 18, 22, 25, 27, 34, 37, 44]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C9_DA_POI_import (sensitivity=0.480)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [0, 6, 8, 22]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C9_DA_POI_import moderately to leave buffer against forecast error

  🟡 [MEDIUM] C10_RT_POI_import (sensitivity=0.420)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [6, 7, 8, 16, 18]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C10_RT_POI_import moderately to leave buffer against forecast error

  🟢 [LOW] C1_DA_PV_balance (sensitivity=0.400)
    Evidence: Maximum dual change is 220.4, mean dual change is 43.4, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+11.62, MAE=48.84
    -> [Objective improvement] Introduce a robustness penalty related to C1_DA_PV_balance in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +11.62); introduce an asymmetric margin in C1_DA_PV_balance to leave more buffer for overestimation

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 1796.7, mean dual change is 1796.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 1796.7, mean dual change is 1796.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 4006.4, mean dual change is 4006.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 4006.4, mean dual change is 4006.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 4006.4, mean dual change is 4006.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 4006.4, mean dual change is 4006.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 4006.4, mean dual change is 4006.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 4006.4, mean dual change is 4006.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 8443.8, mean dual change is 8443.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 7292.6, mean dual change is 7292.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 7292.6, mean dual change is 7292.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 7292.6, mean dual change is 7292.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 4006.4, mean dual change is 4006.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 7292.6, mean dual change is 7292.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 15754.3, mean dual change is 15754.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 4920.9, mean dual change is 4920.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 4920.9, mean dual change is 4920.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 4006.4, mean dual change is 4006.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 4006.4, mean dual change is 4006.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 4006.4, mean dual change is 4006.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 4006.4, mean dual change is 4006.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 4006.4, mean dual change is 4006.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 4006.4, mean dual change is 4006.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 4006.4, mean dual change is 4006.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 4826.7, mean dual change is 4826.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 4826.7, mean dual change is 4826.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 4826.7, mean dual change is 4826.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 4826.7, mean dual change is 4826.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 4826.7, mean dual change is 4826.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 1991.4, mean dual change is 1991.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C8_DA_POI_export (sensitivity=0.300)

  🟢 [LOW] C9_RT_POI_export (sensitivity=0.300)

[Overall Diagnosis]
  Highly sensitive constraints: ['C4_DA_ch_limit', 'C3_DA_dis_limit', 'C4_RT_dis_ramp_down']; these constraints materially affect decisions under forecast error; lambda_RT has the largest systematic bias (-11.80) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20251015 (|objective_diff|=65,519.61)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 94,352.98
  Actual scenario: 28,833.37
  Difference: -65,519.61 (-69.4%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C3_DA_dis_limit
      Sensitivity score: 0.822 | Priority: HIGH
      Dual change: max=85.51, mean=11.00
      Active-set change: -3 intervals
      Additional binding intervals in actual scenario: [5, 13, 15]
      Diagnosis: Maximum dual change is 85.5, indicating that forecast error materially changed the marginal value of this constraint; The actual scenario is binding for 3 more intervals than the forecast scenario

  [2] C8_DA_POI_export
      Sensitivity score: 0.778 | Priority: HIGH
      Dual change: max=89.54, mean=8.42
      Active-set change: +2 intervals
      Additional binding intervals in predicted scenario: [13, 15]
      Diagnosis: Maximum dual change is 89.5, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 2 more intervals than the actual scenario; Additional binding intervals: [13, 15]

  [3] C3_RT_ch_limit
      Sensitivity score: 0.689 | Priority: MEDIUM
      Dual change: max=22.33, mean=2.18
      Active-set change: +10 intervals
      Additional binding intervals in predicted scenario: [3, 6, 20, 22, 25, 26, 27, 34, 42, 43, 46, 47]
      Additional binding intervals in actual scenario: [1, 28]
      Diagnosis: The forecast scenario is binding for 10 more intervals than the actual scenario; Additional binding intervals: [3, 6, 20, 22, 25, 26, 27, 34, 42, 43, 46, 47]

  [4] C2_RT_dis_limit
      Sensitivity score: 0.679 | Priority: MEDIUM
      Dual change: max=19.73, mean=2.78
      Active-set change: -8 intervals
      Additional binding intervals in predicted scenario: [13, 35, 41]
      Additional binding intervals in actual scenario: [20, 22, 25, 31, 33, 34, 40, 42, 43, 46, 47]
      Diagnosis: The actual scenario is binding for 8 more intervals than the forecast scenario

  [5] C4_DA_ch_limit
      Sensitivity score: 0.671 | Priority: MEDIUM
      Dual change: max=32.66, mean=4.17
      Active-set change: +4 intervals
      Additional binding intervals in predicted scenario: [0, 9, 10, 11, 13, 15, 16]
      Additional binding intervals in actual scenario: [8, 14, 20]
      Diagnosis: The forecast scenario is binding for 4 more intervals than the actual scenario; Additional binding intervals: [0, 9, 10, 11, 13, 15, 16]

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 15.30
    Dominant constraint: C1_DA_PV_balance (contribution 58.9%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 17.17
    Dominant constraint: C6_RT_SOC_dyn_42 (contribution 2.9%)

  SOC_DA:
    Maximum change: 0.81, mean change: 0.28
    Dominant constraint: C6_RT_SOC_dyn_42 (contribution 2.9%)

  P_PV_DA:
    Maximum change: 53.21, mean change: 4.51
    Dominant constraint: C1_DA_PV_balance (contribution 38.5%)

  P_PV2B_DA:
    Maximum change: 50.00, mean change: 2.08
    Dominant constraint: C4_DA_ch_limit (contribution 58.9%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C3_DA_dis_limit (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.33
    Dominant constraint: C1_DA_PV_balance (contribution 60.9%)

  P_dis_RT:
    Maximum change: 30.00, mean change: 7.41
    Dominant constraint: C1_RT_PV_balance (contribution 30.1%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 10.42
    Dominant constraint: C1_DA_PV_balance (contribution 44.8%)

  SOC_RT:
    Maximum change: 0.29, mean change: 0.14
    Dominant constraint: C1_DA_PV_balance (contribution 47.3%)

  P_PV_RT:
    Maximum change: 51.34, mean change: 5.06
    Dominant constraint: C1_RT_PV_balance (contribution 45.7%)

  P_PV2B_RT:
    Maximum change: 50.00, mean change: 4.38
    Dominant constraint: C1_RT_PV_balance (contribution 48.5%)

  P_curt_RT:
    Maximum change: 41.38, mean change: 0.86
    Dominant constraint: C3_RT_ch_limit (contribution 40.7%)

  u_RT:
    Maximum change: 1.00, mean change: 0.25
    Dominant constraint: C1_RT_PV_balance (contribution 32.5%)

[Improvement Suggestions]
  Showing top 82 of 82 suggestions

  🔴 [HIGH] C3_DA_dis_limit (sensitivity=0.822)
    Evidence: The actual scenario is additionally binding for 3 intervals (intervals [5, 13, 15]), indicating that forecast error hid the need for this constraint
    Evidence: Maximum dual change is 85.5, mean dual change is 11.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Tighten] Add a safety margin to C3_DA_dis_limit to prevent forecast error from causing the constraint to be overlooked
    -> [Objective improvement] Introduce a robustness penalty related to C3_DA_dis_limit in the objective to reduce sensitivity to forecast error

  🔴 [HIGH] C8_DA_POI_export (sensitivity=0.778)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [13, 15]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 89.5, mean dual change is 8.4, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+50.08, MAE=50.08
    -> [Relax] Relax the boundary of C8_DA_POI_export moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C8_DA_POI_export in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +50.08); introduce an asymmetric margin in C8_DA_POI_export to leave more buffer for overestimation

  🟡 [MEDIUM] C3_RT_ch_limit (sensitivity=0.689)
    Evidence: The forecast scenario is additionally binding for 10 intervals (intervals [3, 6, 20, 22, 25, 26, 27, 34, 42, 43, 46, 47]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=+8.87, MAE=18.65
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +8.87); introduce an asymmetric margin in C3_RT_ch_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C2_RT_dis_limit (sensitivity=0.679)
    Evidence: The actual scenario is additionally binding for 8 intervals (intervals [20, 22, 25, 31, 33, 34, 40, 42, 43, 46, 47]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked

  🟡 [MEDIUM] C4_DA_ch_limit (sensitivity=0.671)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [0, 9, 10, 11, 13, 15, 16]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_DA, bias=+50.08, MAE=50.08
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +50.08); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for overestimation

  🟡 [MEDIUM] C4_RT_dis_ramp_up (sensitivity=0.662)
    Evidence: The forecast scenario is additionally binding for 5 intervals (intervals [19, 24, 30, 32, 35, 45]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=+8.87, MAE=18.65
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically overestimated (bias +8.87); introduce an asymmetric margin in C4_RT_dis_ramp_up to leave more buffer for overestimation

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.646)
    Evidence: The forecast scenario is additionally binding for 7 intervals (intervals [1, 5, 18, 25, 31, 40, 43]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_down (sensitivity=0.640)
    Evidence: The forecast scenario is additionally binding for 7 intervals (intervals [0, 7, 19, 26, 32, 41, 45]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.608)
    Evidence: The forecast scenario is additionally binding for 4 intervals (intervals [16, 20, 25, 31, 43]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C9_DA_POI_import (sensitivity=0.420)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [0, 6, 9]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C9_DA_POI_import moderately to leave buffer against forecast error

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 8789.7, mean dual change is 8789.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 8789.7, mean dual change is 8789.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 9002.9, mean dual change is 9002.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 9002.9, mean dual change is 9002.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 9002.9, mean dual change is 9002.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 9002.9, mean dual change is 9002.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 9002.9, mean dual change is 9002.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 9002.9, mean dual change is 9002.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 9002.9, mean dual change is 9002.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 9002.9, mean dual change is 9002.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 9002.9, mean dual change is 9002.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 9002.9, mean dual change is 9002.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 8789.7, mean dual change is 8789.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 7983.0, mean dual change is 7983.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 8789.7, mean dual change is 8789.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 8789.7, mean dual change is 8789.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 8789.7, mean dual change is 8789.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 8165.0, mean dual change is 8165.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 8660.2, mean dual change is 8660.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 8660.2, mean dual change is 8660.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 8660.2, mean dual change is 8660.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 537.7, mean dual change is 537.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 9128.5, mean dual change is 9128.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 9128.5, mean dual change is 9128.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 8529.3, mean dual change is 8529.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 8529.3, mean dual change is 8529.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 8529.3, mean dual change is 8529.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_47 (sensitivity=0.400)
    Evidence: Maximum dual change is 8529.3, mean dual change is 8529.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_47 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 1831.6, mean dual change is 1831.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C1_DA_PV_balance (sensitivity=0.394)
    Evidence: Maximum dual change is 98.5, mean dual change is 41.7, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=+50.08, MAE=50.08
    -> [Objective improvement] Introduce a robustness penalty related to C1_DA_PV_balance in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically overestimated (bias +50.08); introduce an asymmetric margin in C1_DA_PV_balance to leave more buffer for overestimation

  🟢 [LOW] C10_RT_POI_import (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [3, 6]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C10_RT_POI_import moderately to leave buffer against forecast error

  🟢 [LOW] C9_RT_POI_export (sensitivity=0.354)

[Overall Diagnosis]
  Highly sensitive constraints: ['C3_DA_dis_limit', 'C8_DA_POI_export']; these constraints materially affect decisions under forecast error; lambda_DA has the largest systematic bias (+50.08) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20251011 (|objective_diff|=65,141.01)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 81,810.36
  Actual scenario: 16,669.35
  Difference: -65,141.01 (-79.6%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C4_DA_ch_limit
      Sensitivity score: 0.877 | Priority: HIGH
      Dual change: max=69.22, mean=9.50
      Active-set change: +10 intervals
      Additional binding intervals in predicted scenario: [0, 5, 6, 11, 12, 13, 14, 15, 22, 23]
      Diagnosis: Maximum dual change is 69.2, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 10 more intervals than the actual scenario; Additional binding intervals: [0, 5, 6, 11, 12, 13, 14, 15, 22, 23]

  [2] C3_DA_dis_limit
      Sensitivity score: 0.796 | Priority: HIGH
      Dual change: max=64.08, mean=13.00
      Active-set change: -4 intervals
      Additional binding intervals in predicted scenario: [20]
      Additional binding intervals in actual scenario: [1, 10, 14, 17, 18]
      Diagnosis: Maximum dual change is 64.1, indicating that forecast error materially changed the marginal value of this constraint; The actual scenario is binding for 4 more intervals than the forecast scenario

  [3] C4_RT_dis_ramp_up
      Sensitivity score: 0.694 | Priority: MEDIUM
      Dual change: max=23.51, mean=1.54
      Active-set change: +6 intervals
      Additional binding intervals in predicted scenario: [5, 7, 15, 23, 29, 36, 38, 45]
      Additional binding intervals in actual scenario: [35, 41]
      Diagnosis: The forecast scenario is binding for 6 more intervals than the actual scenario; Additional binding intervals: [5, 7, 15, 23, 29, 36, 38, 45]

  [4] C2_RT_dis_limit
      Sensitivity score: 0.694 | Priority: MEDIUM
      Dual change: max=23.48, mean=2.95
      Active-set change: -10 intervals
      Additional binding intervals in predicted scenario: [36, 40, 41, 42]
      Additional binding intervals in actual scenario: [6, 8, 9, 15, 19, 24, 26, 29, 30, 31, 37, 38, 39, 46]
      Diagnosis: The actual scenario is binding for 10 more intervals than the forecast scenario

  [5] C3_RT_ch_limit
      Sensitivity score: 0.689 | Priority: MEDIUM
      Dual change: max=22.14, mean=2.59
      Active-set change: +23 intervals
      Additional binding intervals in predicted scenario: [0, 1, 2, 3, 6, 8, 9, 11, 12, 15, 16, 17, 18, 19, 21, 24, 25, 26, 27, 29, 32, 34, 35, 46]
      Additional binding intervals in actual scenario: [5]
      Diagnosis: The forecast scenario is binding for 23 more intervals than the actual scenario; Additional binding intervals: [0, 1, 2, 3, 6, 8, 9, 11, 12, 15, 16, 17, 18, 19, 21, 24, 25, 26, 27, 29, 32, 34, 35, 46]

[Decision Change Attribution]

  P_dis_DA:
    Maximum change: 50.00, mean change: 14.63
    Dominant constraint: C1_DA_PV_balance (contribution 48.9%)

  P_ch_DA:
    Maximum change: 50.00, mean change: 17.77
    Dominant constraint: C5_DA_SOC_dyn_7 (contribution 3.6%)

  SOC_DA:
    Maximum change: 0.53, mean change: 0.17
    Dominant constraint: C5_DA_SOC_dyn_7 (contribution 3.6%)

  P_PV_DA:
    Maximum change: 33.01, mean change: 5.54
    Dominant constraint: C1_DA_PV_balance (contribution 35.1%)

  P_PV2B_DA:
    Maximum change: 50.00, mean change: 2.08
    Dominant constraint: C1_DA_PV_balance (contribution 45.2%)

  P_curt_DA:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: C4_DA_ch_limit (contribution 0.0%)

  u_DA:
    Maximum change: 1.00, mean change: 0.29
    Dominant constraint: C1_DA_PV_balance (contribution 46.3%)

  P_dis_RT:
    Maximum change: 50.00, mean change: 15.06
    Dominant constraint: C1_DA_PV_balance (contribution 28.8%)

  P_ch_RT:
    Maximum change: 50.00, mean change: 17.82
    Dominant constraint: C5_DA_SOC_dyn_7 (contribution 3.6%)

  SOC_RT:
    Maximum change: 0.57, mean change: 0.19
    Dominant constraint: C5_DA_SOC_dyn_7 (contribution 3.6%)

  P_PV_RT:
    Maximum change: 49.36, mean change: 5.22
    Dominant constraint: C1_RT_PV_balance (contribution 46.6%)

  P_PV2B_RT:
    Maximum change: 45.34, mean change: 3.60
    Dominant constraint: C1_RT_PV_balance (contribution 47.1%)

  P_curt_RT:
    Maximum change: 45.67, mean change: 1.38
    Dominant constraint: C1_RT_PV_balance (contribution 45.5%)

  u_RT:
    Maximum change: 1.00, mean change: 0.33
    Dominant constraint: C1_DA_PV_balance (contribution 35.7%)

[Improvement Suggestions]
  Showing top 84 of 84 suggestions

  🔴 [HIGH] C4_DA_ch_limit (sensitivity=0.877)
    Evidence: The forecast scenario is additionally binding for 10 intervals (intervals [0, 5, 6, 11, 12, 13, 14, 15, 22, 23]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 69.2, mean dual change is 9.5, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=-5.38, MAE=37.79
    -> [Relax] Relax the boundary of C4_DA_ch_limit moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to C4_DA_ch_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically underestimated (bias -5.38); introduce an asymmetric margin in C4_DA_ch_limit to leave more buffer for underestimation

  🔴 [HIGH] C3_DA_dis_limit (sensitivity=0.796)
    Evidence: The actual scenario is additionally binding for 4 intervals (intervals [1, 10, 14, 17, 18]), indicating that forecast error hid the need for this constraint
    Evidence: Maximum dual change is 64.1, mean dual change is 13.0, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=-5.38, MAE=37.79
    -> [Tighten] Add a safety margin to C3_DA_dis_limit to prevent forecast error from causing the constraint to be overlooked
    -> [Objective improvement] Introduce a robustness penalty related to C3_DA_dis_limit in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically underestimated (bias -5.38); introduce an asymmetric margin in C3_DA_dis_limit to leave more buffer for underestimation

  🟡 [MEDIUM] C4_RT_dis_ramp_up (sensitivity=0.694)
    Evidence: The forecast scenario is additionally binding for 6 intervals (intervals [5, 7, 15, 23, 29, 36, 38, 45]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C2_RT_dis_limit (sensitivity=0.694)
    Evidence: The actual scenario is additionally binding for 10 intervals (intervals [6, 8, 9, 15, 19, 24, 26, 29, 30, 31, 37, 38, 39, 46]), indicating that forecast error hid the need for this constraint
    Evidence: Related forecast error: lambda_RT, bias=-11.12, MAE=21.91
    -> [Tighten] Add a safety margin to C2_RT_dis_limit to prevent forecast error from causing the constraint to be overlooked
    -> [Asymmetric constraint] lambda_RT is systematically underestimated (bias -11.12); introduce an asymmetric margin in C2_RT_dis_limit to leave more buffer for underestimation

  🟡 [MEDIUM] C3_RT_ch_limit (sensitivity=0.689)
    Evidence: The forecast scenario is additionally binding for 23 intervals (intervals [0, 1, 2, 3, 6, 8, 9, 11, 12, 15, 16, 17, 18, 19, 21, 24, 25, 26, 27, 29, 32, 34, 35, 46]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: lambda_RT, bias=-11.12, MAE=21.91
    -> [Relax] Relax the boundary of C3_RT_ch_limit moderately to leave buffer against forecast error
    -> [Asymmetric constraint] lambda_RT is systematically underestimated (bias -11.12); introduce an asymmetric margin in C3_RT_ch_limit to leave more buffer for underestimation

  🟡 [MEDIUM] C4_RT_dis_ramp_down (sensitivity=0.638)
    Evidence: The forecast scenario is additionally binding for 5 intervals (intervals [6, 9, 18, 25, 31, 37, 43, 46]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C4_RT_dis_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C10_RT_POI_import (sensitivity=0.600)
    Evidence: The forecast scenario is additionally binding for 6 intervals (intervals [0, 1, 2, 3, 11, 12, 34]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C10_RT_POI_import moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_up (sensitivity=0.581)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [6, 9, 19, 31, 33, 43, 46]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_up moderately to leave buffer against forecast error

  🟡 [MEDIUM] C5_RT_ch_ramp_down (sensitivity=0.529)
    Evidence: The forecast scenario is additionally binding for 3 intervals (intervals [7, 13, 21, 23, 36]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C5_RT_ch_ramp_down moderately to leave buffer against forecast error

  🟡 [MEDIUM] C8_DA_POI_export (sensitivity=0.507)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [14, 18]), indicating that forecast error triggered the constraint too early
    Evidence: Related forecast error: f_PV_DA, bias=+0.03, MAE=0.03
    -> [Relax] Relax the boundary of C8_DA_POI_export moderately to leave buffer against forecast error
    -> [Asymmetric constraint] f_PV_DA is systematically overestimated (bias +0.03); introduce an asymmetric margin in C8_DA_POI_export to leave more buffer for overestimation

  🟡 [MEDIUM] C9_DA_POI_import (sensitivity=0.420)
    Evidence: The forecast scenario is additionally binding for 2 intervals (intervals [0, 5, 7, 22]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C9_DA_POI_import moderately to leave buffer against forecast error

  🟢 [LOW] C5_DA_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 5074.3, mean dual change is 5074.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 5074.3, mean dual change is 5074.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 292.6, mean dual change is 292.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 292.6, mean dual change is 292.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 292.6, mean dual change is 292.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 292.6, mean dual change is 292.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 292.6, mean dual change is 292.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 292.6, mean dual change is 292.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 292.6, mean dual change is 292.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 5900.6, mean dual change is 5900.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 5900.6, mean dual change is 5900.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 5900.6, mean dual change is 5900.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 7833.2, mean dual change is 7833.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 5900.6, mean dual change is 5900.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 4956.2, mean dual change is 4956.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 4956.2, mean dual change is 4956.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 4956.2, mean dual change is 4956.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 7833.2, mean dual change is 7833.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 7833.2, mean dual change is 7833.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 7833.2, mean dual change is 7833.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 7833.2, mean dual change is 7833.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 8123.9, mean dual change is 8123.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 8123.9, mean dual change is 8123.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C5_DA_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 8123.9, mean dual change is 8123.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C5_DA_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_0 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_0 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_1 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_1 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_10 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_10 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_11 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_11 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_12 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_12 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_13 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_13 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_14 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_14 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_15 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_15 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_16 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_16 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_17 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_17 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_18 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_18 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_19 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_19 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_2 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_2 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_20 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_20 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_21 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_21 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_22 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_22 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_23 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_23 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_24 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_24 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_25 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_25 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_26 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_26 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_27 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_27 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_28 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_28 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_29 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_29 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_3 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_3 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_30 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_30 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_31 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_31 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_32 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_32 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_33 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_33 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_34 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_34 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_35 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_35 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_36 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_36 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_37 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_37 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_38 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_38 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_39 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_39 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_4 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_4 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_40 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_40 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_41 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_41 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_42 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_42 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_43 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_43 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_44 (sensitivity=0.400)
    Evidence: Maximum dual change is 4450.6, mean dual change is 4450.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_44 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_45 (sensitivity=0.400)
    Evidence: Maximum dual change is 4450.6, mean dual change is 4450.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_45 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_46 (sensitivity=0.400)
    Evidence: Maximum dual change is 4450.6, mean dual change is 4450.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_46 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_5 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_5 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_6 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_6 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_7 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_7 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_8 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_8 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C6_RT_SOC_dyn_9 (sensitivity=0.400)
    Evidence: Maximum dual change is 2211.0, mean dual change is 2211.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to C6_RT_SOC_dyn_9 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] C1_DA_PV_balance (sensitivity=0.384)
    Evidence: Maximum dual change is 96.1, mean dual change is 30.2, indicating that forecast error materially changed the marginal value of this constraint
    Evidence: Related forecast error: lambda_DA, bias=-5.38, MAE=37.79
    -> [Objective improvement] Introduce a robustness penalty related to C1_DA_PV_balance in the objective to reduce sensitivity to forecast error
    -> [Asymmetric constraint] lambda_DA is systematically underestimated (bias -5.38); introduce an asymmetric margin in C1_DA_PV_balance to leave more buffer for underestimation

  🟢 [LOW] C9_RT_POI_export (sensitivity=0.300)

[Overall Diagnosis]
  Highly sensitive constraints: ['C4_DA_ch_limit', 'C3_DA_dis_limit']; these constraints materially affect decisions under forecast error; lambda_RT has the largest systematic bias (-11.12) and is the main trigger of constraint sensitivity

[Top 150 Constraint Attribution Report Across Remaining Periods]
  Aggregated from 4 remaining periods; showing top 87 of 87 constraints by average sensitivity.

  [1] C4_DA_ch_limit
    Average sensitivity: 0.729 | Max sensitivity: 0.814 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=63.319, dual_mean=7.806, binding=4.750, slack_max_ratio=50000000.000, slack_mean_ratio=15115052.973
    Priority counts: HIGH=3, MEDIUM=1, LOW=0
    Representative diagnosis: Maximum dual change is 104.4, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [5, 10, 11, 23]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately; High-priority improvement item
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [2] C2_RT_dis_limit
    Average sensitivity: 0.678 | Max sensitivity: 0.725 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=23.345, dual_mean=3.214, binding=8.750, slack_max_ratio=28269796.464, slack_mean_ratio=1905678.155
    Priority counts: HIGH=1, MEDIUM=3, LOW=0
    Representative diagnosis: The actual scenario is binding for 8 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [3] C3_RT_ch_limit
    Average sensitivity: 0.674 | Max sensitivity: 0.704 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=18.416, dual_mean=1.931, binding=10.500, slack_max_ratio=50000000.000, slack_mean_ratio=15213496.194
    Priority counts: HIGH=1, MEDIUM=3, LOW=0
    Representative diagnosis: The forecast scenario is binding for 7 more intervals than the actual scenario; Additional binding intervals: [4, 11, 17, 19, 22, 24, 25, 26, 27, 28, 31, 32, 33, 43]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [4] C4_RT_dis_ramp_up
    Average sensitivity: 0.667 | Max sensitivity: 0.729 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=16.641, dual_mean=1.095, binding=7.000, slack_max_ratio=46096543.750, slack_mean_ratio=5249339.030
    Priority counts: HIGH=1, MEDIUM=3, LOW=0
    Representative diagnosis: The forecast scenario is binding for 5 more intervals than the actual scenario; Additional binding intervals: [10, 13, 18, 21, 23, 41]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [5] C3_DA_dis_limit
    Average sensitivity: 0.649 | Max sensitivity: 0.786 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=77.003, dual_mean=10.864, binding=1.500, slack_max_ratio=31153642.927, slack_mean_ratio=2019425.477
    Priority counts: HIGH=2, MEDIUM=2, LOW=0
    Representative diagnosis: Maximum dual change is 53.5, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [17, 19, 22]
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin; High-priority improvement item
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [6] C4_RT_dis_ramp_down
    Average sensitivity: 0.647 | Max sensitivity: 0.697 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=15.600, dual_mean=0.741, binding=5.750, slack_max_ratio=43597722.286, slack_mean_ratio=4409919.073
    Priority counts: HIGH=0, MEDIUM=4, LOW=0
    Representative diagnosis: The forecast scenario is binding for 4 more intervals than the actual scenario; Additional binding intervals: [12, 19, 22, 25, 39]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [7] C5_RT_ch_ramp_up
    Average sensitivity: 0.577 | Max sensitivity: 0.688 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=12.990, dual_mean=0.839, binding=3.750, slack_max_ratio=60000000.000, slack_mean_ratio=4599223.851
    Priority counts: HIGH=0, MEDIUM=4, LOW=0
    Representative diagnosis: The forecast scenario is binding for 3 more intervals than the actual scenario; Additional binding intervals: [3, 15, 19, 22]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [8] C5_RT_ch_ramp_down
    Average sensitivity: 0.575 | Max sensitivity: 0.676 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=8.704, dual_mean=0.432, binding=4.000, slack_max_ratio=52500000.000, slack_mean_ratio=4328224.907
    Priority counts: HIGH=0, MEDIUM=4, LOW=0
    Representative diagnosis: The forecast scenario is binding for 4 more intervals than the actual scenario; Additional binding intervals: [2, 4, 7, 10, 21, 23]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [9] C8_DA_POI_export
    Average sensitivity: 0.478 | Max sensitivity: 0.623 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=36.925, dual_mean=4.039, binding=0.500, slack_max_ratio=58656081.634, slack_mean_ratio=2712649.788
    Priority counts: HIGH=0, MEDIUM=3, LOW=1
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [10] C9_RT_POI_export
    Average sensitivity: 0.460 | Max sensitivity: 0.599 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=13.729, dual_mean=0.686, binding=1.750, slack_max_ratio=21476813.596, slack_mean_ratio=856252.292
    Priority counts: HIGH=0, MEDIUM=3, LOW=1
    Representative diagnosis: The forecast scenario is binding for 2 more intervals than the actual scenario; Additional binding intervals: [27, 28, 31, 33]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [11] C5_DA_SOC_dyn_0
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=7092.626, dual_mean=7092.626, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 5160.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [12] C5_DA_SOC_dyn_1
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=7092.626, dual_mean=7092.626, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 5160.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [13] C5_DA_SOC_dyn_10
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=8808.996, dual_mean=8808.996, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 9686.4, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [14] C5_DA_SOC_dyn_11
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=8808.996, dual_mean=8808.996, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 9686.4, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [15] C5_DA_SOC_dyn_12
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=8808.996, dual_mean=8808.996, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 9686.4, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [16] C5_DA_SOC_dyn_13
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=8808.996, dual_mean=8808.996, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 9686.4, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [17] C5_DA_SOC_dyn_14
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=8808.996, dual_mean=8808.996, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 9686.4, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [18] C5_DA_SOC_dyn_15
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=8709.913, dual_mean=8709.913, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 9686.4, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [19] C5_DA_SOC_dyn_16
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=8131.088, dual_mean=8131.088, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 9686.4, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [20] C5_DA_SOC_dyn_17
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=8111.565, dual_mean=8111.565, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 9608.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [21] C5_DA_SOC_dyn_18
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=8111.565, dual_mean=8111.565, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 9608.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [22] C5_DA_SOC_dyn_19
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=8111.565, dual_mean=8111.565, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 9608.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [23] C5_DA_SOC_dyn_2
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=7092.626, dual_mean=7092.626, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 5160.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [24] C5_DA_SOC_dyn_20
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=11001.057, dual_mean=11001.057, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 11679.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [25] C5_DA_SOC_dyn_21
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=13257.552, dual_mean=13257.552, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 11679.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [26] C5_DA_SOC_dyn_22
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=14996.819, dual_mean=14996.819, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 11679.3, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [27] C5_DA_SOC_dyn_3
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=6528.012, dual_mean=6528.012, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 5160.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [28] C5_DA_SOC_dyn_4
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=6528.012, dual_mean=6528.012, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 5160.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [29] C5_DA_SOC_dyn_5
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=6528.012, dual_mean=6528.012, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 5160.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [30] C5_DA_SOC_dyn_6
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=6528.012, dual_mean=6528.012, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 5160.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [31] C5_DA_SOC_dyn_7
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=6938.108, dual_mean=6938.108, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8983.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [32] C5_DA_SOC_dyn_8
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=7602.377, dual_mean=7602.377, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 8983.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [33] C5_DA_SOC_dyn_9
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=7940.246, dual_mean=7940.246, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 9686.4, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [34] C6_RT_SOC_dyn_0
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=2961.160, dual_mean=2961.160, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 2539.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [35] C6_RT_SOC_dyn_1
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=2961.160, dual_mean=2961.160, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 2539.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [36] C6_RT_SOC_dyn_10
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=2961.160, dual_mean=2961.160, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 2539.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [37] C6_RT_SOC_dyn_11
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=2961.160, dual_mean=2961.160, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 2539.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [38] C6_RT_SOC_dyn_12
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=2795.845, dual_mean=2795.845, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 1878.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [39] C6_RT_SOC_dyn_13
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=2795.845, dual_mean=2795.845, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 1878.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [40] C6_RT_SOC_dyn_14
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=2594.100, dual_mean=2594.100, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 1878.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [41] C6_RT_SOC_dyn_15
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=2594.100, dual_mean=2594.100, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 1878.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [42] C6_RT_SOC_dyn_16
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=2604.088, dual_mean=2604.088, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 1878.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [43] C6_RT_SOC_dyn_17
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=2604.088, dual_mean=2604.088, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 1878.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [44] C6_RT_SOC_dyn_18
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=2797.698, dual_mean=2797.698, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 1878.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [45] C6_RT_SOC_dyn_19
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=2797.698, dual_mean=2797.698, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 1878.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [46] C6_RT_SOC_dyn_2
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=2961.160, dual_mean=2961.160, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 2539.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [47] C6_RT_SOC_dyn_20
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=2267.932, dual_mean=2267.932, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 1878.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [48] C6_RT_SOC_dyn_21
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=2267.932, dual_mean=2267.932, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 1878.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [49] C6_RT_SOC_dyn_22
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=2267.932, dual_mean=2267.932, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 1878.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [50] C6_RT_SOC_dyn_23
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=2267.932, dual_mean=2267.932, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 1878.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [51] C6_RT_SOC_dyn_24
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=2267.932, dual_mean=2267.932, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 1878.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [52] C6_RT_SOC_dyn_25
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=2080.644, dual_mean=2080.644, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 1878.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [53] C6_RT_SOC_dyn_26
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=2080.644, dual_mean=2080.644, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 1878.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [54] C6_RT_SOC_dyn_27
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=1901.242, dual_mean=1901.242, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 1878.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [55] C6_RT_SOC_dyn_28
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=1901.242, dual_mean=1901.242, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 1878.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [56] C6_RT_SOC_dyn_29
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=1901.242, dual_mean=1901.242, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 1878.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [57] C6_RT_SOC_dyn_3
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=2961.160, dual_mean=2961.160, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 2539.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [58] C6_RT_SOC_dyn_30
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=1901.242, dual_mean=1901.242, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 1878.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [59] C6_RT_SOC_dyn_31
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=1901.242, dual_mean=1901.242, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 1878.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [60] C6_RT_SOC_dyn_32
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=1495.365, dual_mean=1495.365, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 1878.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [61] C6_RT_SOC_dyn_33
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=1495.365, dual_mean=1495.365, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 1878.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [62] C6_RT_SOC_dyn_34
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=1495.365, dual_mean=1495.365, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 1878.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [63] C6_RT_SOC_dyn_35
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=1495.365, dual_mean=1495.365, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 1878.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [64] C6_RT_SOC_dyn_36
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=1495.365, dual_mean=1495.365, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 1878.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [65] C6_RT_SOC_dyn_37
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=1495.365, dual_mean=1495.365, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 1878.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [66] C6_RT_SOC_dyn_38
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=1495.365, dual_mean=1495.365, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 1878.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [67] C6_RT_SOC_dyn_39
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=1495.365, dual_mean=1495.365, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 1878.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [68] C6_RT_SOC_dyn_4
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=2961.160, dual_mean=2961.160, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 2539.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [69] C6_RT_SOC_dyn_40
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=3250.875, dual_mean=3250.875, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 1878.6, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [70] C6_RT_SOC_dyn_41
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=5065.051, dual_mean=5065.051, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 959.4, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [71] C6_RT_SOC_dyn_42
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=6662.447, dual_mean=6662.447, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 959.4, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [72] C6_RT_SOC_dyn_43
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=7692.032, dual_mean=7692.032, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 10629.7, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [73] C6_RT_SOC_dyn_5
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=2961.160, dual_mean=2961.160, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 2539.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [74] C6_RT_SOC_dyn_6
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=2961.160, dual_mean=2961.160, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 2539.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [75] C6_RT_SOC_dyn_7
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=2961.160, dual_mean=2961.160, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 2539.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [76] C6_RT_SOC_dyn_8
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=2961.160, dual_mean=2961.160, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 2539.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [77] C6_RT_SOC_dyn_9
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=2961.160, dual_mean=2961.160, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 2539.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [78] C10_RT_POI_import
    Average sensitivity: 0.390 | Max sensitivity: 0.480 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=0.000, dual_mean=0.000, binding=1.500, slack_max_ratio=71910750.000, slack_mean_ratio=2897688.180
    Priority counts: HIGH=0, MEDIUM=2, LOW=2
    Representative diagnosis: The actual scenario is binding for 2 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [79] C9_DA_POI_import
    Average sensitivity: 0.390 | Max sensitivity: 0.420 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=0.000, dual_mean=0.000, binding=1.500, slack_max_ratio=87500000.000, slack_mean_ratio=7360406.341
    Priority counts: HIGH=0, MEDIUM=2, LOW=2
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [5, 6]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [80] C1_DA_PV_balance
    Average sensitivity: 0.380 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=119.131, dual_mean=42.586, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Maximum dual change is 116.8, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [81] C6_RT_SOC_dyn_44
    Average sensitivity: 0.300 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=5034.595, dual_mean=5034.595, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [82] C6_RT_SOC_dyn_45
    Average sensitivity: 0.300 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=5034.595, dual_mean=5034.595, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [83] C6_RT_SOC_dyn_46
    Average sensitivity: 0.300 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=5034.595, dual_mean=5034.595, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [84] C6_RT_SOC_dyn_47
    Average sensitivity: 0.300 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=5034.595, dual_mean=5034.595, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [85] C5_DA_SOC_dyn_23
    Average sensitivity: 0.200 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=8458.565, dual_mean=8458.565, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [86] C1_RT_PV_balance
    Average sensitivity: 0.123 | Max sensitivity: 0.142 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=30.660, dual_mean=8.581, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

  [87] C2_DA_PV_must_offer
    Average sensitivity: 0.026 | Max sensitivity: 0.106 | Dominant priority: HIGH
    Covered periods: 4 | Average |objective_diff|: 60,354.99
    Average changes: dual_max=6.623, dual_mean=0.276, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=4
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20251017', '20251018', '20251020', '20251013']

============================================================
