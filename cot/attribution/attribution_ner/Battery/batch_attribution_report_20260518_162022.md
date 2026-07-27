
============================================================
Batch Attribution Analysis Report
============================================================

[Per-Period Objective Summary] (30 periods)
  20250401: objective_diff=-205,528.76, top_constraint=R171, worst_forecast=P_E_hat
  20250402: objective_diff=-215,682.38, top_constraint=R169, worst_forecast=P_E_hat
  20250403: objective_diff=-335,993.75, top_constraint=R169, worst_forecast=P_E_hat
  20250404: objective_diff=-150,277.54, top_constraint=R167, worst_forecast=P_E_hat
  20250405: objective_diff=-66,755.44, top_constraint=R167, worst_forecast=P_E_hat
  20250406: objective_diff=-215,205.16, top_constraint=R167, worst_forecast=P_E_hat
  20250407: objective_diff=-180,368.65, top_constraint=R166, worst_forecast=P_E_hat
  20250408: objective_diff=-349,920.53, top_constraint=R167, worst_forecast=P_E_hat
  20250409: objective_diff=-157,341.45, top_constraint=R166, worst_forecast=P_E_hat
  20250410: objective_diff=-279,559.39, top_constraint=R168, worst_forecast=P_E_hat
  20250411: objective_diff=-427,925.81, top_constraint=R166, worst_forecast=P_E_hat
  20250412: objective_diff=-114,114.41, top_constraint=R169, worst_forecast=P_E_hat
  20250413: objective_diff=-104,628.56, top_constraint=R167, worst_forecast=P_E_hat
  20250414: objective_diff=-463,112.83, top_constraint=R166, worst_forecast=P_E_hat
  20250415: objective_diff=-205,686.64, top_constraint=R167, worst_forecast=P_E_hat
  20250416: objective_diff=-351,001.51, top_constraint=R168, worst_forecast=P_E_hat
  20250417: objective_diff=-208,036.81, top_constraint=R707, worst_forecast=P_E_hat
  20250418: objective_diff=-77,648.33, top_constraint=R167, worst_forecast=P_E_hat
  20250419: objective_diff=-48,881.15, top_constraint=R169, worst_forecast=P_E_hat
  20250420: objective_diff=-165,027.98, top_constraint=R171, worst_forecast=P_E_hat
  20250421: objective_diff=-120,229.76, top_constraint=R171, worst_forecast=P_E_hat
  20250422: objective_diff=-207,420.76, top_constraint=R169, worst_forecast=P_E_hat
  20250423: objective_diff=-82,068.83, top_constraint=R173, worst_forecast=P_E_hat
  20250424: objective_diff=-102,166.70, top_constraint=R168, worst_forecast=P_E_hat
  20250425: objective_diff=-53,169.07, top_constraint=R170, worst_forecast=P_E_hat
  20250426: objective_diff=-54,314.35, top_constraint=R171, worst_forecast=P_E_hat
  20250427: objective_diff=-69,371.20, top_constraint=R169, worst_forecast=P_E_hat
  20250428: objective_diff=-172,908.34, top_constraint=R707, worst_forecast=P_E_hat
  20250429: objective_diff=-89,011.89, top_constraint=R168, worst_forecast=P_E_hat
  20250430: objective_diff=-142,705.12, top_constraint=R173, worst_forecast=P_E_hat

[Optimization Model Attribution Across Periods]

============================================================
Batch Attribution Summary
============================================================

[High-Frequency Sensitive Constraints Across Periods] (30 periods)

  R169:
    Frequency: 10/30 (33.3%)
    Average sensitivity: 0.712
    Average dual change: 925.00
    Cumulative active-set change: 10 intervals

  R171:
    Frequency: 9/30 (30.0%)
    Average sensitivity: 0.760
    Average dual change: 524.92
    Cumulative active-set change: 9 intervals

  R167:
    Frequency: 8/30 (26.7%)
    Average sensitivity: 0.744
    Average dual change: 372.16
    Cumulative active-set change: 8 intervals

  R173:
    Frequency: 6/30 (20.0%)
    Average sensitivity: 0.719
    Average dual change: 418.81
    Cumulative active-set change: 6 intervals

  R166:
    Frequency: 3/30 (10.0%)
    Average sensitivity: 0.565
    Average dual change: 570.58
    Cumulative active-set change: 3 intervals

[Objective Difference Statistics]
  Mean: -180535.44
  Standard deviation: 112116.35
  Max: -48881.15
  Min: -463112.83

[Batch Forecast Bias Summary]
  P_E_hat: avg_MAE=264.15, avg_RMSE=943.67, avg_MBE=+116.23, normal_ratio=0.00, heavy_tail_ratio=1.00, 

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
    objective_pred: 213884
    objective_true: 8355.43
    objective_diff: -205529
    objective_diff_pct: -96.09
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: R171
    top_sensitivity_score: 0.76
    total_binding_change: 124
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 239.73
    overall_diagnosis: Highly sensitive constraints: ['R171']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-212.71) and is the main trigger of constraint sensitivity
    top1_constraint: R171
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 221.47
    top2_constraint: R169
    top2_sensitivity: 0.476433
    top2_binding_change: 1
    top2_dual_max_change: 29.1082
    top3_constraint: R168
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 286.913

  Period: 20250402
    objective_pred: 232776
    objective_true: 17094
    objective_diff: -215682
    objective_diff_pct: -92.66
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R169
    top_sensitivity_score: 0.76
    total_binding_change: 109
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 246.67
    overall_diagnosis: Highly sensitive constraints: ['R169', 'R171']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-218.24) and is the main trigger of constraint sensitivity
    top1_constraint: R169
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 967.858
    top2_constraint: R171
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 907.61
    top3_constraint: R168
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 178.394

  Period: 20250403
    objective_pred: 351260
    objective_true: 15266.6
    objective_diff: -335994
    objective_diff_pct: -95.65
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R169
    top_sensitivity_score: 0.76
    total_binding_change: 103
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 364.48
    overall_diagnosis: Highly sensitive constraints: ['R169', 'R171']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-339.73) and is the main trigger of constraint sensitivity
    top1_constraint: R169
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 1567.52
    top2_constraint: R171
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 1630.92
    top3_constraint: R168
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 248.3

  Period: 20250404
    objective_pred: 171619
    objective_true: 21341.7
    objective_diff: -150278
    objective_diff_pct: -87.56
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R167
    top_sensitivity_score: 0.76
    total_binding_change: 86
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 169.88
    overall_diagnosis: Highly sensitive constraints: ['R167', 'R173']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+10.24) and is the main trigger of constraint sensitivity
    top1_constraint: R167
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 572.199
    top2_constraint: R173
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 861.2
    top3_constraint: R168
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 817.114

  Period: 20250405
    objective_pred: 89747.6
    objective_true: 22992.1
    objective_diff: -66755.4
    objective_diff_pct: -74.38
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R167
    top_sensitivity_score: 0.76
    total_binding_change: 78
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 102.4
    overall_diagnosis: Highly sensitive constraints: ['R167']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+43.04) and is the main trigger of constraint sensitivity
    top1_constraint: R167
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 518.901
    top2_constraint: R172
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 363.638
    top3_constraint: R706
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 110.593

  Period: 20250406
    objective_pred: 235018
    objective_true: 19812.8
    objective_diff: -215205
    objective_diff_pct: -91.57
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R167
    top_sensitivity_score: 0.76
    total_binding_change: 68
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 310.96
    overall_diagnosis: Highly sensitive constraints: ['R167']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+270.93) and is the main trigger of constraint sensitivity
    top1_constraint: R167
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 285.306
    top2_constraint: R170
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 950.881
    top3_constraint: R707
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 159.269

  Period: 20250407
    objective_pred: 303779
    objective_true: 123410
    objective_diff: -180369
    objective_diff_pct: -59.37
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R166
    top_sensitivity_score: 0.76
    total_binding_change: 68
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 452.31
    overall_diagnosis: Highly sensitive constraints: ['R166']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+345.21) and is the main trigger of constraint sensitivity
    top1_constraint: R166
    top1_sensitivity: 0.76
    top1_binding_change: -1
    top1_dual_max_change: 1658.27
    top2_constraint: R170
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 379.755
    top3_constraint: R707
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 5453.62

  Period: 20250408
    objective_pred: 372633
    objective_true: 22712.8
    objective_diff: -349921
    objective_diff_pct: -93.9
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R167
    top_sensitivity_score: 0.76
    total_binding_change: 73
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 435.42
    overall_diagnosis: Highly sensitive constraints: ['R167']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+364.88) and is the main trigger of constraint sensitivity
    top1_constraint: R167
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 568.616
    top2_constraint: R168
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 2791.47
    top3_constraint: R708
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 4138

  Period: 20250409
    objective_pred: 366710
    objective_true: 209369
    objective_diff: -157341
    objective_diff_pct: -42.91
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R166
    top_sensitivity_score: 0.4
    total_binding_change: 80
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 484.03
    overall_diagnosis: P_E_hat has the largest systematic bias (+362.28) and is the main trigger of constraint sensitivity
    top1_constraint: R166
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 1553.8
    top2_constraint: R168
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 487.32
    top3_constraint: R707
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 1019

  Period: 20250410
    objective_pred: 310516
    objective_true: 30956.6
    objective_diff: -279559
    objective_diff_pct: -90.03
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R168
    top_sensitivity_score: 0.4
    total_binding_change: 56
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 531.16
    overall_diagnosis: P_E_hat has the largest systematic bias (+528.37) and is the main trigger of constraint sensitivity
    top1_constraint: R168
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 102.875
    top2_constraint: R707
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 6366.32
    top3_constraint: R708
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 6366.32

  Period: 20250411
    objective_pred: 444529
    objective_true: 16603.2
    objective_diff: -427926
    objective_diff_pct: -96.26
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: R166
    top_sensitivity_score: 0.408
    total_binding_change: 59
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 676.15
    overall_diagnosis: P_E_hat has the largest systematic bias (+674.92) and is the main trigger of constraint sensitivity
    top1_constraint: R166
    top1_sensitivity: 0.408411
    top1_binding_change: -1
    top1_dual_max_change: 12.1028
    top2_constraint: R170
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 704.589
    top3_constraint: R707
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 8790.84

  Period: 20250412
    objective_pred: 133011
    objective_true: 18897.1
    objective_diff: -114114
    objective_diff_pct: -85.79
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R169
    top_sensitivity_score: 0.76
    total_binding_change: 89
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 149.9
    overall_diagnosis: Highly sensitive constraints: ['R169', 'R171']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-114.52) and is the main trigger of constraint sensitivity
    top1_constraint: R169
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 567.439
    top2_constraint: R171
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 163.407
    top3_constraint: R168
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 105.554

  Period: 20250413
    objective_pred: 120045
    objective_true: 15416.1
    objective_diff: -104629
    objective_diff_pct: -87.16
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R167
    top_sensitivity_score: 0.76
    total_binding_change: 91
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 138.44
    overall_diagnosis: Highly sensitive constraints: ['R167', 'R169']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-99.23) and is the main trigger of constraint sensitivity
    top1_constraint: R167
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 144.299
    top2_constraint: R169
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 1160.16
    top3_constraint: R706
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 111.281

  Period: 20250414
    objective_pred: 475033
    objective_true: 11920.5
    objective_diff: -463113
    objective_diff_pct: -97.49
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: R166
    top_sensitivity_score: 0.526
    total_binding_change: 75
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 679.28
    overall_diagnosis: P_E_hat has the largest systematic bias (+676.47) and is the main trigger of constraint sensitivity
    top1_constraint: R166
    top1_sensitivity: 0.525506
    top1_binding_change: -1
    top1_dual_max_change: 41.3764
    top2_constraint: R168
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 1099.41
    top3_constraint: R707
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 9132.27

  Period: 20250415
    objective_pred: 217854
    objective_true: 12167
    objective_diff: -205687
    objective_diff_pct: -94.42
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R167
    top_sensitivity_score: 0.76
    total_binding_change: 110
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 204.39
    overall_diagnosis: Highly sensitive constraints: ['R167', 'R169']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+0.70) and is the main trigger of constraint sensitivity
    top1_constraint: R167
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 436.789
    top2_constraint: R169
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 1659.19
    top3_constraint: R170
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 2023.54

  Period: 20250416
    objective_pred: 363758
    objective_true: 12757
    objective_diff: -351002
    objective_diff_pct: -96.49
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R168
    top_sensitivity_score: 0.4
    total_binding_change: 74
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 532.58
    overall_diagnosis: P_E_hat has the largest systematic bias (+525.11) and is the main trigger of constraint sensitivity
    top1_constraint: R168
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 736.437
    top2_constraint: R707
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 6978.68
    top3_constraint: R708
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 6978.68

  Period: 20250417
    objective_pred: 222356
    objective_true: 14318.9
    objective_diff: -208037
    objective_diff_pct: -93.56
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R707
    top_sensitivity_score: 0.4
    total_binding_change: 89
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 318.66
    overall_diagnosis: P_E_hat has the largest systematic bias (+308.33) and is the main trigger of constraint sensitivity
    top1_constraint: R707
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 261.826
    top2_constraint: R708
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 4560.1
    top3_constraint: R709
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 4560.1

  Period: 20250418
    objective_pred: 94966
    objective_true: 17317.7
    objective_diff: -77648.3
    objective_diff_pct: -81.76
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R167
    top_sensitivity_score: 0.76
    total_binding_change: 60
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 128.8
    overall_diagnosis: Highly sensitive constraints: ['R167']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+77.79) and is the main trigger of constraint sensitivity
    top1_constraint: R167
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 382.227
    top2_constraint: R168
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 177.113
    top3_constraint: R708
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 1108.12

  Period: 20250419
    objective_pred: 61309.6
    objective_true: 12428.5
    objective_diff: -48881.2
    objective_diff_pct: -79.73
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R169
    top_sensitivity_score: 0.76
    total_binding_change: 85
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 74.26
    overall_diagnosis: Highly sensitive constraints: ['R169', 'R171']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-46.37) and is the main trigger of constraint sensitivity
    top1_constraint: R169
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 117.026
    top2_constraint: R171
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 337.512
    top3_constraint: R708
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 519.207

  Period: 20250420
    objective_pred: 174404
    objective_true: 9376.13
    objective_diff: -165028
    objective_diff_pct: -94.62
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R171
    top_sensitivity_score: 0.76
    total_binding_change: 97
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 184.17
    overall_diagnosis: Highly sensitive constraints: ['R171', 'R173']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-159.70) and is the main trigger of constraint sensitivity
    top1_constraint: R171
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 249.117
    top2_constraint: R173
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 284.863
    top3_constraint: R168
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 203.012

  Period: 20250421
    objective_pred: 129247
    objective_true: 9017.09
    objective_diff: -120230
    objective_diff_pct: -93.02
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: R171
    top_sensitivity_score: 0.76
    total_binding_change: 82
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 137.04
    overall_diagnosis: Highly sensitive constraints: ['R171']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-86.89) and is the main trigger of constraint sensitivity
    top1_constraint: R171
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 635.264
    top2_constraint: R169
    top2_sensitivity: 0.631974
    top2_binding_change: 1
    top2_dual_max_change: 67.9936
    top3_constraint: R166
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 264.315

  Period: 20250422
    objective_pred: 217891
    objective_true: 10469.8
    objective_diff: -207421
    objective_diff_pct: -95.19
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R169
    top_sensitivity_score: 0.76
    total_binding_change: 87
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 224.69
    overall_diagnosis: Highly sensitive constraints: ['R169', 'R171']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-191.15) and is the main trigger of constraint sensitivity
    top1_constraint: R169
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 3030.66
    top2_constraint: R171
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 272.237
    top3_constraint: R707
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 839.247

  Period: 20250423
    objective_pred: 90828
    objective_true: 8759.2
    objective_diff: -82068.8
    objective_diff_pct: -90.36
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R173
    top_sensitivity_score: 0.76
    total_binding_change: 67
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 108.12
    overall_diagnosis: Highly sensitive constraints: ['R173']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+88.45) and is the main trigger of constraint sensitivity
    top1_constraint: R173
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 165.384
    top2_constraint: R168
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 458.653
    top3_constraint: R707
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 505.025

  Period: 20250424
    objective_pred: 109358
    objective_true: 7191.26
    objective_diff: -102167
    objective_diff_pct: -93.42
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R168
    top_sensitivity_score: 0.4
    total_binding_change: 67
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 172.96
    overall_diagnosis: P_E_hat has the largest systematic bias (+168.15) and is the main trigger of constraint sensitivity
    top1_constraint: R168
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 207.27
    top2_constraint: R707
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 2057.41
    top3_constraint: R708
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 2057.41

  Period: 20250425
    objective_pred: 59540.6
    objective_true: 6371.57
    objective_diff: -53169.1
    objective_diff_pct: -89.3
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R170
    top_sensitivity_score: 0.4
    total_binding_change: 71
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 79.24
    overall_diagnosis: P_E_hat has the largest systematic bias (+71.30) and is the main trigger of constraint sensitivity
    top1_constraint: R170
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 484.443
    top2_constraint: R707
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 357.178
    top3_constraint: R708
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 646.99

  Period: 20250426
    objective_pred: 59356.2
    objective_true: 5041.85
    objective_diff: -54314.3
    objective_diff_pct: -91.51
    n_high_sensitivity_constraints: 2
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R171
    top_sensitivity_score: 0.76
    total_binding_change: 61
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 66.09
    overall_diagnosis: Highly sensitive constraints: ['R171', 'R173']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-15.75) and is the main trigger of constraint sensitivity
    top1_constraint: R171
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 306.779
    top2_constraint: R173
    top2_sensitivity: 0.76
    top2_binding_change: 1
    top2_dual_max_change: 428.174
    top3_constraint: R707
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 160.019

  Period: 20250427
    objective_pred: 76035.3
    objective_true: 6664.08
    objective_diff: -69371.2
    objective_diff_pct: -91.24
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 2
    top_sensitive_constraint: R169
    top_sensitivity_score: 0.692
    total_binding_change: 98
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 90.58
    overall_diagnosis: P_E_hat has the largest systematic bias (-68.75) and is the main trigger of constraint sensitivity
    top1_constraint: R169
    top1_sensitivity: 0.69233
    top1_binding_change: 1
    top1_dual_max_change: 83.0825
    top2_constraint: R173
    top2_sensitivity: 0.513403
    top2_binding_change: 1
    top2_dual_max_change: 38.3507
    top3_constraint: R708
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 1068.63

  Period: 20250428
    objective_pred: 180395
    objective_true: 7486.63
    objective_diff: -172908
    objective_diff_pct: -95.85
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R707
    top_sensitivity_score: 0.4
    total_binding_change: 61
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
    objective_pred: 96931.9
    objective_true: 7920.03
    objective_diff: -89011.9
    objective_diff_pct: -91.83
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: R168
    top_sensitivity_score: 0.4
    total_binding_change: 72
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 164.01
    overall_diagnosis: P_E_hat has the largest systematic bias (+161.16) and is the main trigger of constraint sensitivity
    top1_constraint: R168
    top1_sensitivity: 0.4
    top1_binding_change: 0
    top1_dual_max_change: 140.426
    top2_constraint: R707
    top2_sensitivity: 0.4
    top2_binding_change: 0
    top2_dual_max_change: 808.738
    top3_constraint: R708
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 1840.17

  Period: 20250430
    objective_pred: 150421
    objective_true: 7715.51
    objective_diff: -142705
    objective_diff_pct: -94.87
    n_high_sensitivity_constraints: 1
    n_medium_sensitivity_constraints: 1
    top_sensitive_constraint: R173
    top_sensitivity_score: 0.76
    total_binding_change: 79
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 160.69
    overall_diagnosis: Highly sensitive constraints: ['R173']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+67.05) and is the main trigger of constraint sensitivity
    top1_constraint: R173
    top1_sensitivity: 0.76
    top1_binding_change: 1
    top1_dual_max_change: 734.911
    top2_constraint: R167
    top2_sensitivity: 0.63578
    top2_binding_change: 1
    top2_dual_max_change: 68.9449
    top3_constraint: R170
    top3_sensitivity: 0.4
    top3_binding_change: 0
    top3_dual_max_change: 285.063

[Detailed Attribution Reports for Top 6 Objective-Impact Periods]

------------------------------------------------------------
Detailed Attribution Report for Period 20250414 (|objective_diff|=463,112.83)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 475,033.29
  Actual scenario: 11,920.46
  Difference: -463,112.83 (-97.5%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R166
      Sensitivity score: 0.526 | Priority: MEDIUM
      Dual change: max=41.38, mean=41.38
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [2] R168
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=1099.41, mean=1099.41
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 1099.4, indicating that forecast error materially changed the marginal value of this constraint

  [3] R707
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=9132.27, mean=9132.27
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 9132.3, indicating that forecast error materially changed the marginal value of this constraint

  [4] R708
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=9132.27, mean=9132.27
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 9132.3, indicating that forecast error materially changed the marginal value of this constraint

  [5] R709
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=9132.27, mean=9132.27
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 9132.3, indicating that forecast error materially changed the marginal value of this constraint

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 2.23
    Dominant constraint: R707 (contribution 24.7%)

  P_c:
    Maximum change: 49.97, mean change: 3.61
    Dominant constraint: R166 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 2.43
    Dominant constraint: R707 (contribution 24.7%)

  u:
    Maximum change: 1.00, mean change: 0.12
    Dominant constraint: R707 (contribution 24.7%)

  E:
    Maximum change: 26.88, mean change: 5.39
    Dominant constraint: R707 (contribution 24.7%)

[Improvement Suggestions]
  Showing top 90 of 90 suggestions

  🟡 [MEDIUM] R166 (sensitivity=0.526)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R166 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R168 (sensitivity=0.400)
    Evidence: Maximum dual change is 1099.4, mean dual change is 1099.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R168 in the objective to reduce sensitivity to forecast error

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
    Evidence: Maximum dual change is 620.0, mean dual change is 620.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R710 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R711 (sensitivity=0.400)
    Evidence: Maximum dual change is 464.0, mean dual change is 464.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R711 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R712 (sensitivity=0.400)
    Evidence: Maximum dual change is 103.9, mean dual change is 103.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R712 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R76 (sensitivity=0.400)
    Evidence: Maximum dual change is 3270.4, mean dual change is 3270.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R76 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R370 (sensitivity=0.380)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R370 moderately to leave buffer against forecast error

  🟢 [LOW] R131 (sensitivity=0.380)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R131 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R170 (sensitivity=0.368)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R170 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R520 (sensitivity=0.365)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R520 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R410 (sensitivity=0.365)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R410 moderately to leave buffer against forecast error

  🟢 [LOW] R139 (sensitivity=0.365)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R139 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R408 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R408 moderately to leave buffer against forecast error

  🟢 [LOW] R157 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R157 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R518 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R518 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R417 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R417 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R407 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R407 moderately to leave buffer against forecast error

  🟢 [LOW] R519 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R519 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R368 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R368 moderately to leave buffer against forecast error

  🟢 [LOW] R409 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R409 moderately to leave buffer against forecast error

  🟢 [LOW] R497 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R497 moderately to leave buffer against forecast error

  🟢 [LOW] R367 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R367 moderately to leave buffer against forecast error

  🟢 [LOW] R517 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R517 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R572 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R572 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R419 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R419 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R522 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R522 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R369 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R369 moderately to leave buffer against forecast error

  🟢 [LOW] R135 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R135 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R145 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R145 moderately to leave buffer against forecast error

  🟢 [LOW] R372 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R372 moderately to leave buffer against forecast error

  🟢 [LOW] R392 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R392 moderately to leave buffer against forecast error

  🟢 [LOW] R441 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R441 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R442 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R442 moderately to leave buffer against forecast error

  🟢 [LOW] R402 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R402 moderately to leave buffer against forecast error

  🟢 [LOW] R422 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R422 moderately to leave buffer against forecast error

  🟢 [LOW] R382 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R382 moderately to leave buffer against forecast error

  🟢 [LOW] R163 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R163 moderately to leave buffer against forecast error

  🟢 [LOW] R411 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R411 moderately to leave buffer against forecast error

  🟢 [LOW] R531 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R531 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R371 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R371 moderately to leave buffer against forecast error

  🟢 [LOW] R391 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R391 moderately to leave buffer against forecast error

  🟢 [LOW] R501 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R501 moderately to leave buffer against forecast error

  🟢 [LOW] R1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R1 moderately to leave buffer against forecast error

  🟢 [LOW] R27 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R27 moderately to leave buffer against forecast error

  🟢 [LOW] R28 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R28 moderately to leave buffer against forecast error

  🟢 [LOW] R485 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R485 moderately to leave buffer against forecast error

  🟢 [LOW] R525 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R525 moderately to leave buffer against forecast error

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

  🟢 [LOW] R581 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R581 moderately to leave buffer against forecast error

  🟢 [LOW] R641 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R641 moderately to leave buffer against forecast error

  🟢 [LOW] R7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R7 moderately to leave buffer against forecast error

  🟢 [LOW] R72 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R72 moderately to leave buffer against forecast error

  🟢 [LOW] R75 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R75 moderately to leave buffer against forecast error

  🟢 [LOW] R82 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R82 moderately to leave buffer against forecast error

  🟢 [LOW] R172 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R172 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R26 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R26 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R29 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R29 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R375 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R375 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R385 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R385 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R395 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R395 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R405 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R405 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R425 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R425 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R445 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R445 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R542 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R542 to prevent forecast error from causing the constraint to be overlooked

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

  🟢 [LOW] R6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R70 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R70 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R35 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R35 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R83 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R83 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R0 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R0 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R562 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R562 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R74 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R74 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R611 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R611 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R621 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R621 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R53 (sensitivity=0.300)

  🟢 [LOW] R563 (sensitivity=0.300)

  🟢 [LOW] R564 (sensitivity=0.300)

  🟢 [LOW] R565 (sensitivity=0.300)

  🟢 [LOW] R566 (sensitivity=0.300)

  🟢 [LOW] R601 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (+676.47) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250411 (|objective_diff|=427,925.81)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 444,529.04
  Actual scenario: 16,603.24
  Difference: -427,925.81 (-96.3%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R166
      Sensitivity score: 0.408 | Priority: MEDIUM
      Dual change: max=12.10, mean=12.10
      Active-set change: -1 intervals
      Additional binding intervals in actual scenario: [0]
      Diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario

  [2] R170
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=704.59, mean=704.59
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 704.6, indicating that forecast error materially changed the marginal value of this constraint

  [3] R707
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=8790.84, mean=8790.84
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 8790.8, indicating that forecast error materially changed the marginal value of this constraint

  [4] R708
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=8790.84, mean=8790.84
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 8790.8, indicating that forecast error materially changed the marginal value of this constraint

  [5] R709
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=8835.57, mean=8835.57
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 8835.6, indicating that forecast error materially changed the marginal value of this constraint

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 2.08
    Dominant constraint: R166 (contribution 0.0%)

  P_c:
    Maximum change: 25.00, mean change: 1.99
    Dominant constraint: R166 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 2.22
    Dominant constraint: R166 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.10
    Dominant constraint: R166 (contribution 0.0%)

  E:
    Maximum change: 26.88, mean change: 1.74
    Dominant constraint: R166 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 71 of 71 suggestions

  🟡 [MEDIUM] R166 (sensitivity=0.408)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R166 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R170 (sensitivity=0.400)
    Evidence: Maximum dual change is 704.6, mean dual change is 704.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R170 in the objective to reduce sensitivity to forecast error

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
    Evidence: Maximum dual change is 889.8, mean dual change is 889.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R710 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R711 (sensitivity=0.400)
    Evidence: Maximum dual change is 475.0, mean dual change is 475.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R711 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R76 (sensitivity=0.400)
    Evidence: Maximum dual change is 3540.7, mean dual change is 3540.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R76 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R150 (sensitivity=0.364)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R150 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R428 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R428 moderately to leave buffer against forecast error

  🟢 [LOW] R172 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R172 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R352 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R352 moderately to leave buffer against forecast error

  🟢 [LOW] R460 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R460 moderately to leave buffer against forecast error

  🟢 [LOW] R397 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R397 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R399 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R399 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R362 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R362 moderately to leave buffer against forecast error

  🟢 [LOW] R168 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R168 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R129 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R129 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R471 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R471 moderately to leave buffer against forecast error

  🟢 [LOW] R151 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R151 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R361 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R361 moderately to leave buffer against forecast error

  🟢 [LOW] R481 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R481 moderately to leave buffer against forecast error

  🟢 [LOW] R153 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R153 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R391 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R391 moderately to leave buffer against forecast error

  🟢 [LOW] R135 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R135 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R432 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R432 moderately to leave buffer against forecast error

  🟢 [LOW] R452 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R452 moderately to leave buffer against forecast error

  🟢 [LOW] R371 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R371 moderately to leave buffer against forecast error

  🟢 [LOW] R131 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R131 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R472 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R472 moderately to leave buffer against forecast error

  🟢 [LOW] R22 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R22 moderately to leave buffer against forecast error

  🟢 [LOW] R4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R4 moderately to leave buffer against forecast error

  🟢 [LOW] R45 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R45 moderately to leave buffer against forecast error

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

  🟢 [LOW] R75 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R75 moderately to leave buffer against forecast error

  🟢 [LOW] R82 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R82 moderately to leave buffer against forecast error

  🟢 [LOW] R94 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R94 moderately to leave buffer against forecast error

  🟢 [LOW] R23 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R23 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R355 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R355 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R365 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R365 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R435 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R435 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R455 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R455 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R465 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R465 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R475 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R475 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R5 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R5 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R542 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R542 to prevent forecast error from causing the constraint to be overlooked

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

  🟢 [LOW] R572 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R572 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R70 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R70 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R95 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R95 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R83 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R83 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R375 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R375 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R47 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R47 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R552 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R552 to prevent forecast error from causing the constraint to be overlooked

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

  🟢 [LOW] R372 (sensitivity=0.300)

  🟢 [LOW] R440 (sensitivity=0.300)

  🟢 [LOW] R601 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (+674.92) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250416 (|objective_diff|=351,001.51)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 363,758.49
  Actual scenario: 12,756.98
  Difference: -351,001.51 (-96.5%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R168
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=736.44, mean=736.44
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 736.4, indicating that forecast error materially changed the marginal value of this constraint

  [2] R707
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=6978.68, mean=6978.68
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 6978.7, indicating that forecast error materially changed the marginal value of this constraint

  [3] R708
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=6978.68, mean=6978.68
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 6978.7, indicating that forecast error materially changed the marginal value of this constraint

  [4] R709
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=6978.68, mean=6978.68
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 6978.7, indicating that forecast error materially changed the marginal value of this constraint

  [5] R71
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=2846.24, mean=2846.24
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 2846.2, indicating that forecast error materially changed the marginal value of this constraint

[Decision Change Attribution]

  P_d:
    Maximum change: 33.70, mean change: 1.40
    Dominant constraint: R168 (contribution 0.0%)

  P_c:
    Maximum change: 50.00, mean change: 5.01
    Dominant constraint: R168 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 1.76
    Dominant constraint: R168 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.08
    Dominant constraint: R707 (contribution 23.5%)

  E:
    Maximum change: 22.84, mean change: 3.29
    Dominant constraint: R168 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 93 of 93 suggestions

  🟢 [LOW] R168 (sensitivity=0.400)
    Evidence: Maximum dual change is 736.4, mean dual change is 736.4, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R168 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R707 (sensitivity=0.400)
    Evidence: Maximum dual change is 6978.7, mean dual change is 6978.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R707 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R708 (sensitivity=0.400)
    Evidence: Maximum dual change is 6978.7, mean dual change is 6978.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R708 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R709 (sensitivity=0.400)
    Evidence: Maximum dual change is 6978.7, mean dual change is 6978.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R709 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R71 (sensitivity=0.400)
    Evidence: Maximum dual change is 2846.2, mean dual change is 2846.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R71 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R710 (sensitivity=0.400)
    Evidence: Maximum dual change is 501.3, mean dual change is 501.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R710 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R711 (sensitivity=0.400)
    Evidence: Maximum dual change is 452.1, mean dual change is 452.1, indicating that forecast error materially changed the marginal value of this constraint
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

  🟢 [LOW] R76 (sensitivity=0.400)
    Evidence: Maximum dual change is 2556.3, mean dual change is 2556.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R76 in the objective to reduce sensitivity to forecast error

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

  🟢 [LOW] R470 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R470 moderately to leave buffer against forecast error

  🟢 [LOW] R499 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R499 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R300 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R300 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R460 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R460 moderately to leave buffer against forecast error

  🟢 [LOW] R149 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R149 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R562 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R562 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R145 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R145 moderately to leave buffer against forecast error

  🟢 [LOW] R440 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R440 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R438 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R438 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R458 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R458 moderately to leave buffer against forecast error

  🟢 [LOW] R498 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R498 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R468 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R468 moderately to leave buffer against forecast error

  🟢 [LOW] R478 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R478 moderately to leave buffer against forecast error

  🟢 [LOW] R143 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R143 moderately to leave buffer against forecast error

  🟢 [LOW] R280 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R280 moderately to leave buffer against forecast error

  🟢 [LOW] R509 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R509 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R439 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R439 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R429 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R429 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R479 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R479 moderately to leave buffer against forecast error

  🟢 [LOW] R459 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R459 moderately to leave buffer against forecast error

  🟢 [LOW] R427 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R427 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R437 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R437 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R497 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R497 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R507 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R507 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R572 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R572 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R442 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R442 moderately to leave buffer against forecast error

  🟢 [LOW] R462 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R462 moderately to leave buffer against forecast error

  🟢 [LOW] R457 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R457 moderately to leave buffer against forecast error

  🟢 [LOW] R582 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R582 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R166 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R166 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R469 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R469 moderately to leave buffer against forecast error

  🟢 [LOW] R482 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R482 moderately to leave buffer against forecast error

  🟢 [LOW] R477 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R477 moderately to leave buffer against forecast error

  🟢 [LOW] R411 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R411 moderately to leave buffer against forecast error

  🟢 [LOW] R139 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R139 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R467 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R467 moderately to leave buffer against forecast error

  🟢 [LOW] R461 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R461 moderately to leave buffer against forecast error

  🟢 [LOW] R441 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R441 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R481 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R481 moderately to leave buffer against forecast error

  🟢 [LOW] R491 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R491 moderately to leave buffer against forecast error

  🟢 [LOW] R155 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R155 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R431 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R431 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R0 moderately to leave buffer against forecast error

  🟢 [LOW] R452 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R452 moderately to leave buffer against forecast error

  🟢 [LOW] R581 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R581 moderately to leave buffer against forecast error

  🟢 [LOW] R591 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R591 moderately to leave buffer against forecast error

  🟢 [LOW] R61 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R61 moderately to leave buffer against forecast error

  🟢 [LOW] R75 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R75 moderately to leave buffer against forecast error

  🟢 [LOW] R86 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R86 moderately to leave buffer against forecast error

  🟢 [LOW] R92 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R92 moderately to leave buffer against forecast error

  🟢 [LOW] R1 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R1 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R172 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R172 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R174 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R174 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R445 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R445 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R455 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R455 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R465 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R465 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R485 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R485 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R542 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R542 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R57 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R57 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R93 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R93 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R87 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R87 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R55 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R55 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R170 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R170 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R74 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R74 to prevent forecast error from causing the constraint to be overlooked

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

  🟢 [LOW] R471 (sensitivity=0.300)

  🟢 [LOW] R49 (sensitivity=0.300)

  🟢 [LOW] R563 (sensitivity=0.300)

  🟢 [LOW] R564 (sensitivity=0.300)

  🟢 [LOW] R565 (sensitivity=0.300)

  🟢 [LOW] R566 (sensitivity=0.300)

  🟢 [LOW] R601 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (+525.11) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250408 (|objective_diff|=349,920.53)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 372,633.34
  Actual scenario: 22,712.81
  Difference: -349,920.53 (-93.9%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R167
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=568.62, mean=568.62
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: Maximum dual change is 568.6, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [2] R168
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=2791.47, mean=2791.47
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint

  [3] R708
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=4138.00, mean=4138.00
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 4138.0, indicating that forecast error materially changed the marginal value of this constraint

  [4] R709
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=4138.00, mean=4138.00
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 4138.0, indicating that forecast error materially changed the marginal value of this constraint

  [5] R710
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=3829.65, mean=3829.65
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 3829.7, indicating that forecast error materially changed the marginal value of this constraint

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 3.43
    Dominant constraint: R167 (contribution 0.0%)

  P_c:
    Maximum change: 50.00, mean change: 4.37
    Dominant constraint: R167 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 1.19
    Dominant constraint: R167 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.08
    Dominant constraint: R167 (contribution 0.0%)

  E:
    Maximum change: 26.90, mean change: 3.81
    Dominant constraint: R167 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 92 of 92 suggestions

  🔴 [HIGH] R167 (sensitivity=0.760)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 568.6, mean dual change is 568.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of R167 moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to R167 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R168 (sensitivity=0.400)
    Evidence: Maximum dual change is 2791.5, mean dual change is 2791.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R168 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R708 (sensitivity=0.400)
    Evidence: Maximum dual change is 4138.0, mean dual change is 4138.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R708 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R709 (sensitivity=0.400)
    Evidence: Maximum dual change is 4138.0, mean dual change is 4138.0, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R709 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R710 (sensitivity=0.400)
    Evidence: Maximum dual change is 3829.7, mean dual change is 3829.7, indicating that forecast error materially changed the marginal value of this constraint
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

  🟢 [LOW] R706 (sensitivity=0.396)
    Evidence: Maximum dual change is 98.9, mean dual change is 98.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R706 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R707 (sensitivity=0.396)
    Evidence: Maximum dual change is 98.9, mean dual change is 98.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R707 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R550 (sensitivity=0.382)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R550 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R420 (sensitivity=0.366)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R420 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R133 (sensitivity=0.366)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R133 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R135 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R135 moderately to leave buffer against forecast error

  🟢 [LOW] R388 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R388 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R105 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R105 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R417 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R417 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R418 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R418 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R572 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R572 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R428 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R428 moderately to leave buffer against forecast error

  🟢 [LOW] R548 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R548 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R145 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R145 moderately to leave buffer against forecast error

  🟢 [LOW] R387 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R387 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R170 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R170 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R139 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R139 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R439 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R439 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R547 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R547 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R378 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R378 moderately to leave buffer against forecast error

  🟢 [LOW] R377 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R377 moderately to leave buffer against forecast error

  🟢 [LOW] R237 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R237 moderately to leave buffer against forecast error

  🟢 [LOW] R549 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R549 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R119 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R119 moderately to leave buffer against forecast error

  🟢 [LOW] R409 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R409 moderately to leave buffer against forecast error

  🟢 [LOW] R389 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R389 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R307 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R307 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R238 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R238 moderately to leave buffer against forecast error

  🟢 [LOW] R379 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R379 moderately to leave buffer against forecast error

  🟢 [LOW] R308 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R308 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R532 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R532 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R239 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R239 moderately to leave buffer against forecast error

  🟢 [LOW] R309 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R309 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R411 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R411 moderately to leave buffer against forecast error

  🟢 [LOW] R311 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R311 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R441 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R441 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R381 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R381 moderately to leave buffer against forecast error

  🟢 [LOW] R391 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R391 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R13 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R13 moderately to leave buffer against forecast error

  🟢 [LOW] R21 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R21 moderately to leave buffer against forecast error

  🟢 [LOW] R26 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R26 moderately to leave buffer against forecast error

  🟢 [LOW] R281 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R281 moderately to leave buffer against forecast error

  🟢 [LOW] R321 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R321 moderately to leave buffer against forecast error

  🟢 [LOW] R323 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R323 moderately to leave buffer against forecast error

  🟢 [LOW] R324 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R324 moderately to leave buffer against forecast error

  🟢 [LOW] R325 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R325 moderately to leave buffer against forecast error

  🟢 [LOW] R326 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R326 moderately to leave buffer against forecast error

  🟢 [LOW] R535 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R535 moderately to leave buffer against forecast error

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

  🟢 [LOW] R69 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R69 moderately to leave buffer against forecast error

  🟢 [LOW] R72 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R72 moderately to leave buffer against forecast error

  🟢 [LOW] R94 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R94 moderately to leave buffer against forecast error

  🟢 [LOW] R172 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R172 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R20 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R20 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R542 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R542 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R543 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R543 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R544 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R544 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R546 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R546 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R551 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R551 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R95 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R95 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R47 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R47 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R68 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R68 to prevent forecast error from causing the constraint to be overlooked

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

  🟢 [LOW] R562 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R562 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R611 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R611 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R621 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R621 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R631 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R631 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R241 (sensitivity=0.300)

  🟢 [LOW] R533 (sensitivity=0.300)

  🟢 [LOW] R534 (sensitivity=0.300)

  🟢 [LOW] R536 (sensitivity=0.300)

  🟢 [LOW] R563 (sensitivity=0.300)

  🟢 [LOW] R564 (sensitivity=0.300)

  🟢 [LOW] R565 (sensitivity=0.300)

  🟢 [LOW] R566 (sensitivity=0.300)

  🟢 [LOW] R601 (sensitivity=0.300)

  🟢 [LOW] R74 (sensitivity=0.300)

[Overall Diagnosis]
  Highly sensitive constraints: ['R167']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (+364.88) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250403 (|objective_diff|=335,993.75)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 351,260.35
  Actual scenario: 15,266.59
  Difference: -335,993.75 (-95.7%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R169
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=1567.52, mean=1567.52
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: Maximum dual change is 1567.5, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [2] R171
      Sensitivity score: 0.760 | Priority: HIGH
      Dual change: max=1630.92, mean=1630.92
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: Maximum dual change is 1630.9, indicating that forecast error materially changed the marginal value of this constraint; The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]

  [3] R168
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=248.30, mean=248.30
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 248.3, indicating that forecast error materially changed the marginal value of this constraint

  [4] R170
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=273.87, mean=273.87
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 273.9, indicating that forecast error materially changed the marginal value of this constraint

  [5] R172
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=274.47, mean=274.47
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 274.5, indicating that forecast error materially changed the marginal value of this constraint

[Decision Change Attribution]

  P_d:
    Maximum change: 50.00, mean change: 5.23
    Dominant constraint: R169 (contribution 0.0%)

  P_c:
    Maximum change: 50.00, mean change: 6.25
    Dominant constraint: R169 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 3.15
    Dominant constraint: R169 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.19
    Dominant constraint: R169 (contribution 0.0%)

  E:
    Maximum change: 45.00, mean change: 8.03
    Dominant constraint: R169 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 128 of 128 suggestions

  🔴 [HIGH] R169 (sensitivity=0.760)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 1567.5, mean dual change is 1567.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of R169 moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to R169 in the objective to reduce sensitivity to forecast error

  🔴 [HIGH] R171 (sensitivity=0.760)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    Evidence: Maximum dual change is 1630.9, mean dual change is 1630.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Relax] Relax the boundary of R171 moderately to leave buffer against forecast error
    -> [Objective improvement] Introduce a robustness penalty related to R171 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R168 (sensitivity=0.400)
    Evidence: Maximum dual change is 248.3, mean dual change is 248.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R168 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R170 (sensitivity=0.400)
    Evidence: Maximum dual change is 273.9, mean dual change is 273.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R170 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R172 (sensitivity=0.400)
    Evidence: Maximum dual change is 274.5, mean dual change is 274.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R172 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R707 (sensitivity=0.400)
    Evidence: Maximum dual change is 833.7, mean dual change is 833.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R707 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R708 (sensitivity=0.400)
    Evidence: Maximum dual change is 3198.5, mean dual change is 3198.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R708 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R709 (sensitivity=0.400)
    Evidence: Maximum dual change is 3198.5, mean dual change is 3198.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R709 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R710 (sensitivity=0.400)
    Evidence: Maximum dual change is 3198.5, mean dual change is 3198.5, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R710 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R570 (sensitivity=0.369)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R570 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R142 (sensitivity=0.369)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R142 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R560 (sensitivity=0.367)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R560 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R173 (sensitivity=0.367)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R173 moderately to leave buffer against forecast error

  🟢 [LOW] R580 (sensitivity=0.367)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R580 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R568 (sensitivity=0.365)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R568 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R558 (sensitivity=0.364)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R558 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R458 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R458 moderately to leave buffer against forecast error

  🟢 [LOW] R460 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R460 moderately to leave buffer against forecast error

  🟢 [LOW] R578 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R578 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R398 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R398 moderately to leave buffer against forecast error

  🟢 [LOW] R137 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R137 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R450 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R450 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R270 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R270 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R457 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R457 moderately to leave buffer against forecast error

  🟢 [LOW] R438 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R438 moderately to leave buffer against forecast error

  🟢 [LOW] R158 (sensitivity=0.362)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R158 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R440 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R440 moderately to leave buffer against forecast error

  🟢 [LOW] R397 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R397 moderately to leave buffer against forecast error

  🟢 [LOW] R567 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R567 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R557 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R557 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R577 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R577 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R113 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R113 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R277 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R277 moderately to leave buffer against forecast error

  🟢 [LOW] R559 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R559 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R569 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R569 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R579 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R579 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R399 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R399 moderately to leave buffer against forecast error

  🟢 [LOW] R706 (sensitivity=0.361)
    Evidence: Maximum dual change is 90.2, mean dual change is 90.2, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R706 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R392 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R392 moderately to leave buffer against forecast error

  🟢 [LOW] R572 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R572 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R437 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R437 moderately to leave buffer against forecast error

  🟢 [LOW] R279 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R279 moderately to leave buffer against forecast error

  🟢 [LOW] R439 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R439 moderately to leave buffer against forecast error

  🟢 [LOW] R402 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R402 moderately to leave buffer against forecast error

  🟢 [LOW] R542 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R542 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R447 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R447 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R268 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R268 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R159 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R159 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R249 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R249 moderately to leave buffer against forecast error

  🟢 [LOW] R107 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R107 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R289 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R289 moderately to leave buffer against forecast error

  🟢 [LOW] R267 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R267 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R432 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R432 moderately to leave buffer against forecast error

  🟢 [LOW] R412 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R412 moderately to leave buffer against forecast error

  🟢 [LOW] R401 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R401 moderately to leave buffer against forecast error

  🟢 [LOW] R452 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R452 moderately to leave buffer against forecast error

  🟢 [LOW] R251 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R251 moderately to leave buffer against forecast error

  🟢 [LOW] R281 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R281 moderately to leave buffer against forecast error

  🟢 [LOW] R3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R3 moderately to leave buffer against forecast error

  🟢 [LOW] R351 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R351 moderately to leave buffer against forecast error

  🟢 [LOW] R4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R4 moderately to leave buffer against forecast error

  🟢 [LOW] R442 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R442 moderately to leave buffer against forecast error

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

  🟢 [LOW] R565 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R565 moderately to leave buffer against forecast error

  🟢 [LOW] R575 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R575 moderately to leave buffer against forecast error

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

  🟢 [LOW] R67 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R67 moderately to leave buffer against forecast error

  🟢 [LOW] R69 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R69 moderately to leave buffer against forecast error

  🟢 [LOW] R74 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R74 moderately to leave buffer against forecast error

  🟢 [LOW] R81 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R81 moderately to leave buffer against forecast error

  🟢 [LOW] R83 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R83 moderately to leave buffer against forecast error

  🟢 [LOW] R2 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R2 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R395 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R395 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R405 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R405 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R415 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R415 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R425 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R425 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R435 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R435 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R445 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R445 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R455 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R455 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R5 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R5 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R505 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R505 to prevent forecast error from causing the constraint to be overlooked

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

  🟢 [LOW] R66 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R66 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R49 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R49 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R581 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R581 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R80 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R80 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R58 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R58 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R551 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R551 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R591 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R591 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R711 (sensitivity=0.319)
    Evidence: Maximum dual change is 79.7, mean dual change is 79.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R711 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R15 (sensitivity=0.300)

  🟢 [LOW] R154 (sensitivity=0.300)

  🟢 [LOW] R167 (sensitivity=0.300)

  🟢 [LOW] R441 (sensitivity=0.300)

  🟢 [LOW] R459 (sensitivity=0.300)

  🟢 [LOW] R461 (sensitivity=0.300)

  🟢 [LOW] R482 (sensitivity=0.300)

  🟢 [LOW] R483 (sensitivity=0.300)

  🟢 [LOW] R484 (sensitivity=0.300)

  🟢 [LOW] R485 (sensitivity=0.300)

  🟢 [LOW] R486 (sensitivity=0.300)

  🟢 [LOW] R593 (sensitivity=0.300)

  🟢 [LOW] R594 (sensitivity=0.300)

  🟢 [LOW] R595 (sensitivity=0.300)

  🟢 [LOW] R596 (sensitivity=0.300)

  🟢 [LOW] R77 (sensitivity=0.300)

[Overall Diagnosis]
  Highly sensitive constraints: ['R169', 'R171']; these constraints materially affect decisions under forecast error; P_E_hat has the largest systematic bias (-339.73) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250410 (|objective_diff|=279,559.39)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 310,515.96
  Actual scenario: 30,956.57
  Difference: -279,559.39 (-90.0%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] R168
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=102.88, mean=102.88
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 102.9, indicating that forecast error materially changed the marginal value of this constraint

  [2] R707
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=6366.32, mean=6366.32
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 6366.3, indicating that forecast error materially changed the marginal value of this constraint

  [3] R708
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=6366.32, mean=6366.32
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 6366.3, indicating that forecast error materially changed the marginal value of this constraint

  [4] R709
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=6375.73, mean=6375.73
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 6375.7, indicating that forecast error materially changed the marginal value of this constraint

  [5] R71
      Sensitivity score: 0.400 | Priority: LOW
      Dual change: max=1352.80, mean=1352.80
      Active-set change: +0 intervals
      Diagnosis: Maximum dual change is 1352.8, indicating that forecast error materially changed the marginal value of this constraint

[Decision Change Attribution]

  P_d:
    Maximum change: 33.69, mean change: 2.04
    Dominant constraint: R168 (contribution 0.0%)

  P_c:
    Maximum change: 25.00, mean change: 2.74
    Dominant constraint: R168 (contribution 0.0%)

  A:
    Maximum change: 50.00, mean change: 1.72
    Dominant constraint: R168 (contribution 0.0%)

  u:
    Maximum change: 1.00, mean change: 0.06
    Dominant constraint: R168 (contribution 0.0%)

  E:
    Maximum change: 18.12, mean change: 2.98
    Dominant constraint: R168 (contribution 0.0%)

[Improvement Suggestions]
  Showing top 70 of 70 suggestions

  🟢 [LOW] R168 (sensitivity=0.400)
    Evidence: Maximum dual change is 102.9, mean dual change is 102.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R168 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R707 (sensitivity=0.400)
    Evidence: Maximum dual change is 6366.3, mean dual change is 6366.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R707 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R708 (sensitivity=0.400)
    Evidence: Maximum dual change is 6366.3, mean dual change is 6366.3, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R708 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R709 (sensitivity=0.400)
    Evidence: Maximum dual change is 6375.7, mean dual change is 6375.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R709 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R71 (sensitivity=0.400)
    Evidence: Maximum dual change is 1352.8, mean dual change is 1352.8, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R71 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R710 (sensitivity=0.400)
    Evidence: Maximum dual change is 6066.9, mean dual change is 6066.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R710 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R711 (sensitivity=0.400)
    Evidence: Maximum dual change is 469.9, mean dual change is 469.9, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R711 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R712 (sensitivity=0.400)
    Evidence: Maximum dual change is 174.7, mean dual change is 174.7, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R712 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R147 (sensitivity=0.375)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R147 moderately to leave buffer against forecast error

  🟢 [LOW] R448 (sensitivity=0.374)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R448 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R572 (sensitivity=0.367)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R572 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R449 (sensitivity=0.365)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R449 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R115 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R115 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R518 (sensitivity=0.363)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R518 moderately to leave buffer against forecast error

  🟢 [LOW] R161 (sensitivity=0.363)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R161 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R288 (sensitivity=0.362)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R288 moderately to leave buffer against forecast error

  🟢 [LOW] R521 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R521 moderately to leave buffer against forecast error

  🟢 [LOW] R447 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R447 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R517 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R517 moderately to leave buffer against forecast error

  🟢 [LOW] R159 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R159 moderately to leave buffer against forecast error

  🟢 [LOW] R507 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R507 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R519 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R519 moderately to leave buffer against forecast error

  🟢 [LOW] R287 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R287 moderately to leave buffer against forecast error

  🟢 [LOW] R289 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R289 moderately to leave buffer against forecast error

  🟢 [LOW] R467 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R467 moderately to leave buffer against forecast error

  🟢 [LOW] R512 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R512 moderately to leave buffer against forecast error

  🟢 [LOW] R362 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R362 moderately to leave buffer against forecast error

  🟢 [LOW] R242 (sensitivity=0.361)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R242 moderately to leave buffer against forecast error

  🟢 [LOW] R166 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R166 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R582 (sensitivity=0.361)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R582 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R451 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R451 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R109 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R109 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R361 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R361 moderately to leave buffer against forecast error

  🟢 [LOW] R129 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R129 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R117 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R117 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R291 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R291 moderately to leave buffer against forecast error

  🟢 [LOW] R301 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R301 moderately to leave buffer against forecast error

  🟢 [LOW] R261 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R261 moderately to leave buffer against forecast error

  🟢 [LOW] R472 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R472 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R28 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R28 moderately to leave buffer against forecast error

  🟢 [LOW] R571 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R571 moderately to leave buffer against forecast error

  🟢 [LOW] R581 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R581 moderately to leave buffer against forecast error

  🟢 [LOW] R591 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R591 moderately to leave buffer against forecast error

  🟢 [LOW] R621 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R621 moderately to leave buffer against forecast error

  🟢 [LOW] R651 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R651 moderately to leave buffer against forecast error

  🟢 [LOW] R75 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R75 moderately to leave buffer against forecast error

  🟢 [LOW] R85 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of R85 moderately to leave buffer against forecast error

  🟢 [LOW] R152 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R152 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R172 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R172 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R174 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R174 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R245 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R245 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R29 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R29 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R365 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R365 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R515 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R515 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R542 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R542 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R84 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R84 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R26 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R26 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R323 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R323 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R324 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R324 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R325 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R325 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R326 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R326 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R45 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R45 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R74 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R74 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R671 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to R671 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] R714 (sensitivity=0.314)
    Evidence: Maximum dual change is 78.6, mean dual change is 78.6, indicating that forecast error materially changed the marginal value of this constraint
    -> [Objective improvement] Introduce a robustness penalty related to R714 in the objective to reduce sensitivity to forecast error

  🟢 [LOW] R418 (sensitivity=0.300)

  🟢 [LOW] R563 (sensitivity=0.300)

  🟢 [LOW] R564 (sensitivity=0.300)

  🟢 [LOW] R565 (sensitivity=0.300)

  🟢 [LOW] R566 (sensitivity=0.300)

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (+528.37) and is the main trigger of constraint sensitivity

[Top 150 Constraint Attribution Report Across Remaining Periods]
  Aggregated from 24 remaining periods; showing top 150 of 720 constraints by average sensitivity.

  [1] R708
    Average sensitivity: 0.400 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=1924.689, dual_mean=1924.689, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Maximum dual change is 2229.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [2] R709
    Average sensitivity: 0.384 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=2019.892, dual_mean=2019.892, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Maximum dual change is 2229.5, indicating that forecast error materially changed the marginal value of this constraint
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [3] R707
    Average sensitivity: 0.359 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=695.420, dual_mean=695.420, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [4] R710
    Average sensitivity: 0.355 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=1503.163, dual_mean=1503.163, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [5] R553
    Average sensitivity: 0.308 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.750, slack_max_ratio=10389337.297, slack_mean_ratio=10389337.297
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [6] R554
    Average sensitivity: 0.308 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.750, slack_max_ratio=10389337.297, slack_mean_ratio=10389337.297
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [7] R556
    Average sensitivity: 0.308 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.750, slack_max_ratio=10389337.297, slack_mean_ratio=10389337.297
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [8] R173
    Average sensitivity: 0.285 | Max sensitivity: 0.760 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=105.275, dual_mean=105.275, binding=0.500, slack_max_ratio=21033582.413, slack_mean_ratio=21033582.413
    Priority counts: HIGH=5, MEDIUM=1, LOW=18
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [9] R171
    Average sensitivity: 0.284 | Max sensitivity: 0.760 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=128.971, dual_mean=128.971, binding=0.417, slack_max_ratio=18750000.042, slack_mean_ratio=18750000.042
    Priority counts: HIGH=8, MEDIUM=0, LOW=16
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [10] R169
    Average sensitivity: 0.280 | Max sensitivity: 0.760 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=320.182, dual_mean=320.182, binding=0.417, slack_max_ratio=20833333.333, slack_mean_ratio=20833333.333
    Priority counts: HIGH=6, MEDIUM=3, LOW=15
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [11] R168
    Average sensitivity: 0.277 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=144.320, dual_mean=144.320, binding=0.125, slack_max_ratio=0.125, slack_mean_ratio=0.125
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [12] R167
    Average sensitivity: 0.272 | Max sensitivity: 0.760 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=100.508, dual_mean=100.508, binding=0.375, slack_max_ratio=18741973.013, slack_mean_ratio=18741973.013
    Priority counts: HIGH=6, MEDIUM=1, LOW=17
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [13] R555
    Average sensitivity: 0.269 | Max sensitivity: 0.380 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.267, dual_mean=0.267, binding=0.708, slack_max_ratio=14532147.825, slack_mean_ratio=14532147.825
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [14] R565
    Average sensitivity: 0.265 | Max sensitivity: 0.384 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.405, dual_mean=0.405, binding=0.500, slack_max_ratio=17683667.438, slack_mean_ratio=17683667.438
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [15] R170
    Average sensitivity: 0.265 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=222.045, dual_mean=222.045, binding=0.125, slack_max_ratio=0.125, slack_mean_ratio=0.125
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [16] R706
    Average sensitivity: 0.263 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=71.713, dual_mean=71.713, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [17] R545
    Average sensitivity: 0.246 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.625, slack_max_ratio=16647443.301, slack_mean_ratio=16647443.301
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [18] R551
    Average sensitivity: 0.240 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.001, dual_mean=0.001, binding=0.667, slack_max_ratio=0.667, slack_mean_ratio=0.667
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [19] R566
    Average sensitivity: 0.239 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=13872985.645, slack_mean_ratio=13872985.645
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [20] R711
    Average sensitivity: 0.234 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=147.369, dual_mean=147.369, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [21] R543
    Average sensitivity: 0.228 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=8333333.827, slack_mean_ratio=8333333.827
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [22] R544
    Average sensitivity: 0.228 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=8333333.827, slack_mean_ratio=8333333.827
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [23] R546
    Average sensitivity: 0.228 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=8333333.827, slack_mean_ratio=8333333.827
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [24] R581
    Average sensitivity: 0.228 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=1403.597, slack_mean_ratio=1403.597
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [25] R601
    Average sensitivity: 0.226 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.542, slack_max_ratio=10716.445, slack_mean_ratio=10716.445
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [26] R563
    Average sensitivity: 0.224 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=9706319.020, slack_mean_ratio=9706319.020
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [27] R564
    Average sensitivity: 0.224 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=9706319.020, slack_mean_ratio=9706319.020
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [28] R71
    Average sensitivity: 0.219 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=106.190, dual_mean=106.190, binding=0.500, slack_max_ratio=10415328.780, slack_mean_ratio=10415328.780
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [29] R572
    Average sensitivity: 0.211 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.306, dual_mean=0.306, binding=0.583, slack_max_ratio=0.583, slack_mean_ratio=0.583
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [30] R72
    Average sensitivity: 0.210 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.583, slack_max_ratio=8282147.739, slack_mean_ratio=8282147.739
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [31] R75
    Average sensitivity: 0.210 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.583, slack_max_ratio=24581995.219, slack_mean_ratio=24581995.219
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]
    Representative recommendation: The constraint may be too tight; consider relaxing it moderately
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [32] R172
    Average sensitivity: 0.206 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=60.538, dual_mean=60.538, binding=0.208, slack_max_ratio=0.208, slack_mean_ratio=0.208
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [33] R74
    Average sensitivity: 0.205 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=7961599.417, slack_mean_ratio=7961599.417
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [34] R591
    Average sensitivity: 0.205 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=2737.660, slack_mean_ratio=2737.660
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [35] R712
    Average sensitivity: 0.202 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=64.577, dual_mean=64.577, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [36] R441
    Average sensitivity: 0.198 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.009, dual_mean=0.009, binding=0.417, slack_max_ratio=3715278.187, slack_mean_ratio=3715278.187
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [37] R631
    Average sensitivity: 0.195 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.542, slack_max_ratio=9367.719, slack_mean_ratio=9367.719
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [38] R535
    Average sensitivity: 0.192 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=20125301.221, slack_mean_ratio=20125301.221
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [39] R4
    Average sensitivity: 0.192 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=12500000.366, slack_mean_ratio=12500000.366
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [40] R611
    Average sensitivity: 0.192 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=16123.533, slack_mean_ratio=16123.533
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [41] R641
    Average sensitivity: 0.190 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.458, slack_max_ratio=10706.125, slack_mean_ratio=10706.125
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [42] R439
    Average sensitivity: 0.189 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.058, dual_mean=0.058, binding=0.375, slack_max_ratio=3298611.541, slack_mean_ratio=3298611.541
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [43] R5
    Average sensitivity: 0.185 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=12500000.265, slack_mean_ratio=12500000.265
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [44] R580
    Average sensitivity: 0.184 | Max sensitivity: 0.380 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.951, dual_mean=0.951, binding=0.500, slack_max_ratio=2083333.792, slack_mean_ratio=2083333.792
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [45] R562
    Average sensitivity: 0.181 | Max sensitivity: 0.362 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.148, dual_mean=0.148, binding=0.500, slack_max_ratio=0.500, slack_mean_ratio=0.500
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [46] R578
    Average sensitivity: 0.180 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.099, dual_mean=0.099, binding=0.500, slack_max_ratio=2083333.792, slack_mean_ratio=2083333.792
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [47] R542
    Average sensitivity: 0.180 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.097, dual_mean=0.097, binding=0.500, slack_max_ratio=0.500, slack_mean_ratio=0.500
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [48] R552
    Average sensitivity: 0.180 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.095, dual_mean=0.095, binding=0.500, slack_max_ratio=0.500, slack_mean_ratio=0.500
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [49] R577
    Average sensitivity: 0.180 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.076, dual_mean=0.076, binding=0.500, slack_max_ratio=2083333.792, slack_mean_ratio=2083333.792
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [50] R579
    Average sensitivity: 0.180 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.048, dual_mean=0.048, binding=0.500, slack_max_ratio=2083333.792, slack_mean_ratio=2083333.792
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [51] R437
    Average sensitivity: 0.180 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.084, dual_mean=0.084, binding=0.375, slack_max_ratio=2777778.218, slack_mean_ratio=2777778.218
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [52] R69
    Average sensitivity: 0.180 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=20025061.855, slack_mean_ratio=20025061.855
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [53] R95
    Average sensitivity: 0.180 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.500, slack_max_ratio=14581995.344, slack_mean_ratio=14581995.344
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [54] R53
    Average sensitivity: 0.179 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=5958376.424, slack_mean_ratio=5958376.424
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [55] R713
    Average sensitivity: 0.174 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=46.467, dual_mean=46.467, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [56] R26
    Average sensitivity: 0.174 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.458, slack_max_ratio=8835912.468, slack_mean_ratio=8835912.468
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [57] R79
    Average sensitivity: 0.169 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=16663990.419, slack_mean_ratio=16663990.419
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [58] R705
    Average sensitivity: 0.165 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=41.352, dual_mean=41.352, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [59] R94
    Average sensitivity: 0.165 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.458, slack_max_ratio=10416666.917, slack_mean_ratio=10416666.917
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [60] R571
    Average sensitivity: 0.165 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.458, slack_max_ratio=418005.240, slack_mean_ratio=418005.240
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [61] R621
    Average sensitivity: 0.163 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=9367.888, slack_mean_ratio=9367.888
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [62] R381
    Average sensitivity: 0.162 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=1547717.503, slack_mean_ratio=1547717.503
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [63] R166
    Average sensitivity: 0.159 | Max sensitivity: 0.760 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=164.694, dual_mean=164.694, binding=0.083, slack_max_ratio=0.083, slack_mean_ratio=0.083
    Priority counts: HIGH=1, MEDIUM=0, LOW=23
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [64] R533
    Average sensitivity: 0.157 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=8333333.833, slack_mean_ratio=8333333.833
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [65] R534
    Average sensitivity: 0.157 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=8333333.833, slack_mean_ratio=8333333.833
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [66] R536
    Average sensitivity: 0.157 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=8333333.833, slack_mean_ratio=8333333.833
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [67] R371
    Average sensitivity: 0.156 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.001, dual_mean=0.001, binding=0.292, slack_max_ratio=5507577.479, slack_mean_ratio=5507577.479
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [68] R714
    Average sensitivity: 0.153 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=39.374, dual_mean=39.374, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [69] R560
    Average sensitivity: 0.153 | Max sensitivity: 0.367 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.645, dual_mean=0.645, binding=0.417, slack_max_ratio=0.417, slack_mean_ratio=0.417
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [70] R431
    Average sensitivity: 0.151 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.016, dual_mean=0.016, binding=0.333, slack_max_ratio=4369830.768, slack_mean_ratio=4369830.768
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [71] R558
    Average sensitivity: 0.150 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.078, dual_mean=0.078, binding=0.417, slack_max_ratio=0.417, slack_mean_ratio=0.417
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [72] R557
    Average sensitivity: 0.150 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.058, dual_mean=0.058, binding=0.417, slack_max_ratio=0.417, slack_mean_ratio=0.417
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [73] R559
    Average sensitivity: 0.150 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.047, dual_mean=0.047, binding=0.417, slack_max_ratio=0.417, slack_mean_ratio=0.417
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [74] R83
    Average sensitivity: 0.150 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=16661313.959, slack_mean_ratio=16661313.959
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [75] R85
    Average sensitivity: 0.150 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=8325304.396, slack_mean_ratio=8325304.396
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [76] R93
    Average sensitivity: 0.150 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=4166667.000, slack_mean_ratio=4166667.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [77] R561
    Average sensitivity: 0.150 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.417, slack_max_ratio=0.417, slack_mean_ratio=0.417
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [78] R68
    Average sensitivity: 0.150 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=4166667.039, slack_mean_ratio=4166667.039
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [79] R531
    Average sensitivity: 0.148 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.007, dual_mean=0.007, binding=0.375, slack_max_ratio=652184.446, slack_mean_ratio=652184.446
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [80] R28
    Average sensitivity: 0.148 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=5959028.472, slack_mean_ratio=5959028.472
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [81] R411
    Average sensitivity: 0.147 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.001, dual_mean=0.001, binding=0.250, slack_max_ratio=3698351.266, slack_mean_ratio=3698351.266
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [82] R429
    Average sensitivity: 0.145 | Max sensitivity: 0.362 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.068, dual_mean=0.068, binding=0.333, slack_max_ratio=3953164.122, slack_mean_ratio=3953164.122
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [83] R460
    Average sensitivity: 0.141 | Max sensitivity: 0.370 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.401, dual_mean=0.401, binding=0.333, slack_max_ratio=3819445.143, slack_mean_ratio=3819445.143
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [84] R715
    Average sensitivity: 0.140 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=35.079, dual_mean=35.079, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [85] R550
    Average sensitivity: 0.139 | Max sensitivity: 0.383 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=1.077, dual_mean=1.077, binding=0.375, slack_max_ratio=0.375, slack_mean_ratio=0.375
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [86] R397
    Average sensitivity: 0.139 | Max sensitivity: 0.362 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.097, dual_mean=0.097, binding=0.375, slack_max_ratio=9646266.161, slack_mean_ratio=9646266.161
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [87] R399
    Average sensitivity: 0.139 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.047, dual_mean=0.047, binding=0.375, slack_max_ratio=9984877.079, slack_mean_ratio=9984877.079
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [88] R570
    Average sensitivity: 0.137 | Max sensitivity: 0.368 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.527, dual_mean=0.527, binding=0.375, slack_max_ratio=0.375, slack_mean_ratio=0.375
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [89] R548
    Average sensitivity: 0.136 | Max sensitivity: 0.372 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.216, dual_mean=0.216, binding=0.375, slack_max_ratio=0.375, slack_mean_ratio=0.375
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [90] R76
    Average sensitivity: 0.136 | Max sensitivity: 0.400 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=41.581, dual_mean=41.581, binding=0.250, slack_max_ratio=9712108.665, slack_mean_ratio=9712108.665
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [91] R449
    Average sensitivity: 0.136 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.033, dual_mean=0.033, binding=0.250, slack_max_ratio=983033.967, slack_mean_ratio=983033.967
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [92] R547
    Average sensitivity: 0.135 | Max sensitivity: 0.364 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.110, dual_mean=0.110, binding=0.375, slack_max_ratio=0.375, slack_mean_ratio=0.375
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [93] R568
    Average sensitivity: 0.135 | Max sensitivity: 0.362 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.106, dual_mean=0.106, binding=0.375, slack_max_ratio=0.375, slack_mean_ratio=0.375
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [94] R567
    Average sensitivity: 0.135 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.067, dual_mean=0.067, binding=0.375, slack_max_ratio=0.375, slack_mean_ratio=0.375
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [95] R549
    Average sensitivity: 0.135 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.065, dual_mean=0.065, binding=0.375, slack_max_ratio=0.375, slack_mean_ratio=0.375
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [96] R569
    Average sensitivity: 0.135 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.043, dual_mean=0.043, binding=0.375, slack_max_ratio=0.375, slack_mean_ratio=0.375
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [97] R25
    Average sensitivity: 0.135 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=8331995.344, slack_mean_ratio=8331995.344
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [98] R27
    Average sensitivity: 0.135 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=2083333.667, slack_mean_ratio=2083333.667
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [99] R24
    Average sensitivity: 0.135 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=10416666.833, slack_mean_ratio=10416666.833
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [100] R1
    Average sensitivity: 0.135 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.375, slack_max_ratio=6250000.250, slack_mean_ratio=6250000.250
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [101] R49
    Average sensitivity: 0.134 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.125, slack_max_ratio=680011.085, slack_mean_ratio=680011.085
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [102] R458
    Average sensitivity: 0.134 | Max sensitivity: 0.371 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.509, dual_mean=0.509, binding=0.333, slack_max_ratio=2083333.665, slack_mean_ratio=2083333.665
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [103] R585
    Average sensitivity: 0.134 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=10416667.163, slack_mean_ratio=10416667.163
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [104] R447
    Average sensitivity: 0.132 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.035, dual_mean=0.035, binding=0.292, slack_max_ratio=3066367.155, slack_mean_ratio=3066367.155
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [105] R51
    Average sensitivity: 0.131 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=6076389.156, slack_mean_ratio=6076389.156
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [106] R369
    Average sensitivity: 0.131 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.029, dual_mean=0.029, binding=0.333, slack_max_ratio=6918249.298, slack_mean_ratio=6918249.298
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [107] R481
    Average sensitivity: 0.131 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.001, dual_mean=0.001, binding=0.292, slack_max_ratio=1085004.501, slack_mean_ratio=1085004.501
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [108] R77
    Average sensitivity: 0.130 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=7956716.480, slack_mean_ratio=7956716.480
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [109] R361
    Average sensitivity: 0.130 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.002, dual_mean=0.002, binding=0.292, slack_max_ratio=3063627.713, slack_mean_ratio=3063627.713
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [110] R532
    Average sensitivity: 0.130 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.046, dual_mean=0.046, binding=0.292, slack_max_ratio=0.438, slack_mean_ratio=0.438
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [111] R401
    Average sensitivity: 0.130 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.083, slack_max_ratio=1041716.675, slack_mean_ratio=1041716.675
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [112] R0
    Average sensitivity: 0.130 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=8885492.097, slack_mean_ratio=8885492.097
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [113] R583
    Average sensitivity: 0.127 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=10416667.142, slack_mean_ratio=10416667.142
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [114] R584
    Average sensitivity: 0.127 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=10416667.142, slack_mean_ratio=10416667.142
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [115] R586
    Average sensitivity: 0.127 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=10416667.142, slack_mean_ratio=10416667.142
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [116] R438
    Average sensitivity: 0.126 | Max sensitivity: 0.363 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.576, dual_mean=0.576, binding=0.333, slack_max_ratio=4166666.930, slack_mean_ratio=4166666.930
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [117] R575
    Average sensitivity: 0.126 | Max sensitivity: 0.365 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.052, dual_mean=0.052, binding=0.292, slack_max_ratio=13185334.559, slack_mean_ratio=13185334.559
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [118] R421
    Average sensitivity: 0.123 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.002, dual_mean=0.002, binding=0.167, slack_max_ratio=1111111.515, slack_mean_ratio=1111111.515
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [119] R143
    Average sensitivity: 0.123 | Max sensitivity: 0.365 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.731, dual_mean=0.731, binding=0.333, slack_max_ratio=6233941.833, slack_mean_ratio=6233941.833
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [120] R145
    Average sensitivity: 0.123 | Max sensitivity: 0.367 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.647, dual_mean=0.647, binding=0.333, slack_max_ratio=8514190.911, slack_mean_ratio=8514190.911
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [121] R81
    Average sensitivity: 0.122 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=16661313.882, slack_mean_ratio=16661313.882
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [122] R131
    Average sensitivity: 0.122 | Max sensitivity: 0.369 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.266, dual_mean=0.266, binding=0.333, slack_max_ratio=76036.702, slack_mean_ratio=76036.702
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [123] R448
    Average sensitivity: 0.122 | Max sensitivity: 0.362 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.393, dual_mean=0.393, binding=0.333, slack_max_ratio=2083333.625, slack_mean_ratio=2083333.625
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [124] R451
    Average sensitivity: 0.121 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.004, dual_mean=0.004, binding=0.167, slack_max_ratio=0.469, slack_mean_ratio=0.469
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [125] R457
    Average sensitivity: 0.121 | Max sensitivity: 0.363 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.080, dual_mean=0.080, binding=0.208, slack_max_ratio=2083333.652, slack_mean_ratio=2083333.652
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [126] R163
    Average sensitivity: 0.121 | Max sensitivity: 0.364 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.160, dual_mean=0.160, binding=0.333, slack_max_ratio=12467883.333, slack_mean_ratio=12467883.333
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [127] R522
    Average sensitivity: 0.120 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.044, dual_mean=0.044, binding=0.333, slack_max_ratio=0.333, slack_mean_ratio=0.333
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [128] R511
    Average sensitivity: 0.120 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.002, dual_mean=0.002, binding=0.167, slack_max_ratio=1166785.762, slack_mean_ratio=1166785.762
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [129] R525
    Average sensitivity: 0.120 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=16666666.667, slack_mean_ratio=16666666.667
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [130] R92
    Average sensitivity: 0.120 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=12500000.083, slack_mean_ratio=12500000.083
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [131] R84
    Average sensitivity: 0.120 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.333, slack_max_ratio=8333333.500, slack_mean_ratio=8333333.500
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [132] R688
    Average sensitivity: 0.119 | Max sensitivity: 0.252 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=29.751, dual_mean=29.751, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [133] R367
    Average sensitivity: 0.116 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.044, dual_mean=0.044, binding=0.292, slack_max_ratio=6742349.826, slack_mean_ratio=6742349.826
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [134] R391
    Average sensitivity: 0.115 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.208, slack_max_ratio=2646045.956, slack_mean_ratio=2646045.956
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [135] R459
    Average sensitivity: 0.115 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.035, dual_mean=0.035, binding=0.167, slack_max_ratio=2777778.043, slack_mean_ratio=2777778.043
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [136] R409
    Average sensitivity: 0.114 | Max sensitivity: 0.361 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.038, dual_mean=0.038, binding=0.250, slack_max_ratio=4975315.679, slack_mean_ratio=4975315.679
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [137] R70
    Average sensitivity: 0.111 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=5525060.281, slack_mean_ratio=5525060.281
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [138] R3
    Average sensitivity: 0.111 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=6250000.187, slack_mean_ratio=6250000.187
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [139] R689
    Average sensitivity: 0.111 | Max sensitivity: 0.203 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=27.751, dual_mean=27.751, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [140] R323
    Average sensitivity: 0.108 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.167, slack_max_ratio=685334.729, slack_mean_ratio=685334.729
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [141] R324
    Average sensitivity: 0.108 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.167, slack_max_ratio=685334.729, slack_mean_ratio=685334.729
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [142] R325
    Average sensitivity: 0.108 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.167, slack_max_ratio=685334.729, slack_mean_ratio=685334.729
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [143] R326
    Average sensitivity: 0.108 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.167, slack_max_ratio=685334.729, slack_mean_ratio=685334.729
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [144] R428
    Average sensitivity: 0.108 | Max sensitivity: 0.366 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.679, dual_mean=0.679, binding=0.292, slack_max_ratio=2835717.859, slack_mean_ratio=2835717.859
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [145] R29
    Average sensitivity: 0.107 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=8333333.466, slack_mean_ratio=8333333.466
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [146] R471
    Average sensitivity: 0.106 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.001, dual_mean=0.001, binding=0.208, slack_max_ratio=520833.604, slack_mean_ratio=520833.604
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [147] R251
    Average sensitivity: 0.106 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.250, slack_max_ratio=2154116.111, slack_mean_ratio=2154116.111
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [148] R430
    Average sensitivity: 0.105 | Max sensitivity: 0.375 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.452, dual_mean=0.452, binding=0.250, slack_max_ratio=2273397.834, slack_mean_ratio=2273397.834
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [149] R87
    Average sensitivity: 0.105 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.292, slack_max_ratio=8331995.261, slack_mean_ratio=8331995.261
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

  [150] R382
    Average sensitivity: 0.105 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 133,689.55
    Average changes: dual_max=0.004, dual_mean=0.004, binding=0.292, slack_max_ratio=4507194.611, slack_mean_ratio=4507194.611
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250402', '20250406', '20250417', '20250422', '20250415']

============================================================
