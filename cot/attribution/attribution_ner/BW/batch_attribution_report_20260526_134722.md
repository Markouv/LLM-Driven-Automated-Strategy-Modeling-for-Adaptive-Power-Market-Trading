
============================================================
Batch Attribution Analysis Report
============================================================

[Per-Period Objective Summary] (30 periods)
  20251101: objective_diff=-650,290.65, worst_forecast=P_E_hat
  20251102: objective_diff=-112,959.99, worst_forecast=P_E_hat
  20251103: objective_diff=-85,210.14, worst_forecast=P_E_hat
  20251104: objective_diff=+181,848.28, worst_forecast=P_E_hat
  20251105: objective_diff=-602,493.53, worst_forecast=P_E_hat
  20251106: objective_diff=+211,412.77, worst_forecast=P_E_hat
  20251107: objective_diff=+317,430.67, worst_forecast=P_E_hat
  20251108: objective_diff=+120,886.99, worst_forecast=P_E_hat
  20251109: objective_diff=-432,934.32, worst_forecast=P_E_hat
  20251110: objective_diff=+234,600.63, worst_forecast=P_E_hat
  20251111: objective_diff=+171,968.77, worst_forecast=P_E_hat
  20251112: objective_diff=+357,168.52, worst_forecast=P_E_hat
  20251113: objective_diff=+447,804.83, worst_forecast=P_E_hat
  20251114: objective_diff=+549,041.59, worst_forecast=P_E_hat
  20251115: objective_diff=-334,425.82, worst_forecast=P_E_hat
  20251116: objective_diff=+173,500.18, worst_forecast=P_E_hat
  20251117: objective_diff=+112,540.67, worst_forecast=P_E_hat
  20251118: objective_diff=+584,116.88, worst_forecast=P_E_hat
  20251119: objective_diff=+601,216.12, worst_forecast=P_E_hat
  20251120: objective_diff=+109,496.50, worst_forecast=P_E_hat
  20251121: objective_diff=+141,757.89, worst_forecast=P_E_hat
  20251122: objective_diff=+748,290.22, worst_forecast=P_E_hat
  20251123: objective_diff=+801,265.60, worst_forecast=P_E_hat
  20251124: objective_diff=+532,469.85, worst_forecast=P_E_hat
  20251125: objective_diff=-555,753.80, worst_forecast=P_E_hat
  20251126: objective_diff=+320,695.82, worst_forecast=P_E_hat
  20251127: objective_diff=+277,465.62, worst_forecast=P_E_hat
  20251128: objective_diff=+705,515.23, worst_forecast=P_E_hat
  20251129: objective_diff=+280,355.74, worst_forecast=P_E_hat
  20251130: objective_diff=+672,379.82, worst_forecast=P_E_hat

[Optimization Model Attribution Across Periods]

============================================================
Batch Attribution Summary
============================================================

[Objective Difference Statistics]
  Mean: +195972.03
  Standard deviation: 400019.42
  Max: +801265.60
  Min: -650290.65

[Batch Forecast Bias Summary]
  P_E_hat: avg_MAE=17.43, avg_RMSE=22.53, avg_MBE=-7.39, normal_ratio=0.23, heavy_tail_ratio=0.93, worst_grade=INVALID

[Pooled Forecast-vs-Actual Statistical Analysis Across All Periods]

[Forecast Error Statistics]
  P_E_hat: MAE=17.43, bias=-7.39, MAPE=559025.6%

[Forecast-vs-Actual Bias Statistical Analysis]
  Features analyzed: 1
  Worst feature by RMSE: P_E_hat (RMSE=23.16)
  Non-normal features: ['P_E_hat']
  Heavy-tail features: ['P_E_hat']
  Unreliable features: ['P_E_hat']
  Showing top 1 of 1 feature bias reports

  [Feature] P_E_hat
    Accuracy: MAE=17.43, RMSE=23.16, MAPE=92.97%, MBE=-7.39, R2=0.995
    Distribution: std=21.95, skew=+0.97, kurtosis=+4.79, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-34.91, P50=-10.04, P95=29.63, heavy_tail=True (extreme_ratio=5.21%)
    Temporal: serial_corr=True, trend=退化 (+11178654332.23)
    Conditional: high_vol_mape=0.00%, calm_mape=5589327253.38%, direction_acc=92.78%
    Usability: INVALID | The forecast is invalid and the arbitrage logic cannot be trusted. | Recommended action: Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.

[Batch Summary Rows]

  Period: 20251101
    objective_pred: 2.58601e+06
    objective_true: 1.93572e+06
    objective_diff: -650291
    objective_diff_pct: -25.15
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 23.17
    overall_diagnosis: P_E_hat has the largest systematic bias (+4.66) and is the main trigger of constraint sensitivity

  Period: 20251102
    objective_pred: 2.01469e+06
    objective_true: 1.90173e+06
    objective_diff: -112960
    objective_diff_pct: -5.61
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 18.76
    overall_diagnosis: P_E_hat has the largest systematic bias (-3.49) and is the main trigger of constraint sensitivity

  Period: 20251103
    objective_pred: 4.0142e+06
    objective_true: 3.92899e+06
    objective_diff: -85210.1
    objective_diff_pct: -2.12
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 20.03
    overall_diagnosis: P_E_hat has the largest systematic bias (+1.08) and is the main trigger of constraint sensitivity

  Period: 20251104
    objective_pred: 1.87643e+06
    objective_true: 2.05828e+06
    objective_diff: 181848
    objective_diff_pct: 9.69
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 21.54
    overall_diagnosis: P_E_hat has the largest systematic bias (-8.74) and is the main trigger of constraint sensitivity

  Period: 20251105
    objective_pred: 1.81015e+06
    objective_true: 1.20765e+06
    objective_diff: -602494
    objective_diff_pct: -33.28
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 21.71
    overall_diagnosis: P_E_hat has the largest systematic bias (+5.34) and is the main trigger of constraint sensitivity

  Period: 20251106
    objective_pred: 3.11277e+06
    objective_true: 3.32418e+06
    objective_diff: 211413
    objective_diff_pct: 6.79
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 19.79
    overall_diagnosis: P_E_hat has the largest systematic bias (-7.91) and is the main trigger of constraint sensitivity

  Period: 20251107
    objective_pred: 1.73778e+06
    objective_true: 2.05521e+06
    objective_diff: 317431
    objective_diff_pct: 18.27
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 13.83
    overall_diagnosis: P_E_hat has the largest systematic bias (-9.14) and is the main trigger of constraint sensitivity

  Period: 20251108
    objective_pred: 661833
    objective_true: 782720
    objective_diff: 120887
    objective_diff_pct: 18.27
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 12.17
    overall_diagnosis: P_E_hat has the largest systematic bias (-5.67) and is the main trigger of constraint sensitivity

  Period: 20251109
    objective_pred: 2.25546e+06
    objective_true: 1.82253e+06
    objective_diff: -432934
    objective_diff_pct: -19.19
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 19.02
    overall_diagnosis: P_E_hat has the largest systematic bias (+2.92) and is the main trigger of constraint sensitivity

  Period: 20251110
    objective_pred: 2.75117e+06
    objective_true: 2.98577e+06
    objective_diff: 234601
    objective_diff_pct: 8.53
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 20.55
    overall_diagnosis: P_E_hat has the largest systematic bias (-9.81) and is the main trigger of constraint sensitivity

  Period: 20251111
    objective_pred: 927994
    objective_true: 1.09996e+06
    objective_diff: 171969
    objective_diff_pct: 18.53
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 15.83
    overall_diagnosis: P_E_hat has the largest systematic bias (-9.40) and is the main trigger of constraint sensitivity

  Period: 20251112
    objective_pred: 997141
    objective_true: 1.35431e+06
    objective_diff: 357169
    objective_diff_pct: 35.82
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 19.86
    overall_diagnosis: P_E_hat has the largest systematic bias (-13.31) and is the main trigger of constraint sensitivity

  Period: 20251113
    objective_pred: 595788
    objective_true: 1.04359e+06
    objective_diff: 447805
    objective_diff_pct: 75.16
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 16.66
    overall_diagnosis: P_E_hat has the largest systematic bias (-13.28) and is the main trigger of constraint sensitivity

  Period: 20251114
    objective_pred: 1.45659e+06
    objective_true: 2.00563e+06
    objective_diff: 549042
    objective_diff_pct: 37.69
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 10.45
    overall_diagnosis: P_E_hat has the largest systematic bias (-9.83) and is the main trigger of constraint sensitivity

  Period: 20251115
    objective_pred: 1.99762e+06
    objective_true: 1.66319e+06
    objective_diff: -334426
    objective_diff_pct: -16.74
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 19.49
    overall_diagnosis: P_E_hat has the largest systematic bias (+1.17) and is the main trigger of constraint sensitivity

  Period: 20251116
    objective_pred: 1.17991e+06
    objective_true: 1.35341e+06
    objective_diff: 173500
    objective_diff_pct: 14.7
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 7.76
    overall_diagnosis: P_E_hat has the largest systematic bias (-3.44) and is the main trigger of constraint sensitivity

  Period: 20251117
    objective_pred: 408548
    objective_true: 521088
    objective_diff: 112541
    objective_diff_pct: 27.55
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 15.73
    overall_diagnosis: P_E_hat has the largest systematic bias (-7.50) and is the main trigger of constraint sensitivity

  Period: 20251118
    objective_pred: 923360
    objective_true: 1.50748e+06
    objective_diff: 584117
    objective_diff_pct: 63.26
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 18.53
    overall_diagnosis: P_E_hat has the largest systematic bias (-14.35) and is the main trigger of constraint sensitivity

  Period: 20251119
    objective_pred: 1.78444e+06
    objective_true: 2.38566e+06
    objective_diff: 601216
    objective_diff_pct: 33.69
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 18.58
    overall_diagnosis: P_E_hat has the largest systematic bias (-14.29) and is the main trigger of constraint sensitivity

  Period: 20251120
    objective_pred: 4.26199e+06
    objective_true: 4.37149e+06
    objective_diff: 109496
    objective_diff_pct: 2.57
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 16.18
    overall_diagnosis: P_E_hat has the largest systematic bias (-5.71) and is the main trigger of constraint sensitivity

  Period: 20251121
    objective_pred: 3.21381e+06
    objective_true: 3.35557e+06
    objective_diff: 141758
    objective_diff_pct: 4.41
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 10.73
    overall_diagnosis: P_E_hat has the largest systematic bias (-3.56) and is the main trigger of constraint sensitivity

  Period: 20251122
    objective_pred: 782597
    objective_true: 1.53089e+06
    objective_diff: 748290
    objective_diff_pct: 95.62
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 17.71
    overall_diagnosis: P_E_hat has the largest systematic bias (-15.73) and is the main trigger of constraint sensitivity

  Period: 20251123
    objective_pred: 2.52607e+06
    objective_true: 3.32733e+06
    objective_diff: 801266
    objective_diff_pct: 31.72
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 21.46
    overall_diagnosis: P_E_hat has the largest systematic bias (-17.77) and is the main trigger of constraint sensitivity

  Period: 20251124
    objective_pred: 1.04043e+06
    objective_true: 1.5729e+06
    objective_diff: 532470
    objective_diff_pct: 51.18
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 12.7
    overall_diagnosis: P_E_hat has the largest systematic bias (-11.66) and is the main trigger of constraint sensitivity

  Period: 20251125
    objective_pred: 9.77589e+06
    objective_true: 9.22014e+06
    objective_diff: -555754
    objective_diff_pct: -5.68
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 18.33
    overall_diagnosis: P_E_hat has the largest systematic bias (+9.15) and is the main trigger of constraint sensitivity

  Period: 20251126
    objective_pred: 1.8803e+07
    objective_true: 1.91236e+07
    objective_diff: 320696
    objective_diff_pct: 1.71
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 17.48
    overall_diagnosis: P_E_hat has the largest systematic bias (-6.51) and is the main trigger of constraint sensitivity

  Period: 20251127
    objective_pred: 1.79512e+06
    objective_true: 2.07259e+06
    objective_diff: 277466
    objective_diff_pct: 15.46
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 23.75
    overall_diagnosis: P_E_hat has the largest systematic bias (-9.28) and is the main trigger of constraint sensitivity

  Period: 20251128
    objective_pred: 2.3728e+06
    objective_true: 3.07831e+06
    objective_diff: 705515
    objective_diff_pct: 29.73
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 17.64
    overall_diagnosis: P_E_hat has the largest systematic bias (-15.15) and is the main trigger of constraint sensitivity

  Period: 20251129
    objective_pred: 965677
    objective_true: 1.24603e+06
    objective_diff: 280356
    objective_diff_pct: 29.03
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 12.56
    overall_diagnosis: P_E_hat has the largest systematic bias (-9.60) and is the main trigger of constraint sensitivity

  Period: 20251130
    objective_pred: 25981.8
    objective_true: 698362
    objective_diff: 672380
    objective_diff_pct: 2587.88
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 20.96
    overall_diagnosis: P_E_hat has the largest systematic bias (-20.96) and is the main trigger of constraint sensitivity

============================================================
