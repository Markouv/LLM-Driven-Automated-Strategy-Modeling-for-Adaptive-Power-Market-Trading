
============================================================
Batch Attribution Analysis Report
============================================================

[Per-Period Objective Summary] (28 periods)
  20250201: objective_diff=+1,969,912.02, worst_forecast=P_E_hat
  20250202: objective_diff=+1,592,801.55, worst_forecast=P_E_hat
  20250203: objective_diff=+2,753,007.95, worst_forecast=P_E_hat
  20250204: objective_diff=+680,666.30, worst_forecast=P_E_hat
  20250205: objective_diff=+1,904,282.25, worst_forecast=P_E_hat
  20250206: objective_diff=+1,906,020.09, worst_forecast=P_E_hat
  20250207: objective_diff=+2,460,951.00, worst_forecast=P_E_hat
  20250208: objective_diff=+1,890,626.54, worst_forecast=P_E_hat
  20250209: objective_diff=+907,471.85, worst_forecast=P_E_hat
  20250210: objective_diff=+2,009,463.45, worst_forecast=P_E_hat
  20250211: objective_diff=+1,300,896.96, worst_forecast=P_E_hat
  20250212: objective_diff=+1,978,478.56, worst_forecast=P_E_hat
  20250213: objective_diff=+1,132,521.05, worst_forecast=P_E_hat
  20250214: objective_diff=+1,836,117.26, worst_forecast=P_E_hat
  20250215: objective_diff=+1,461,975.31, worst_forecast=P_E_hat
  20250216: objective_diff=+1,319,024.45, worst_forecast=P_E_hat
  20250217: objective_diff=+1,213,110.09, worst_forecast=P_E_hat
  20250218: objective_diff=+1,531,012.33, worst_forecast=P_E_hat
  20250219: objective_diff=+1,415,319.48, worst_forecast=P_E_hat
  20250220: objective_diff=+311,977.50, worst_forecast=P_E_hat
  20250221: objective_diff=+756,228.41, worst_forecast=P_E_hat
  20250222: objective_diff=+646,010.79, worst_forecast=P_E_hat
  20250223: objective_diff=+990,060.91, worst_forecast=P_E_hat
  20250224: objective_diff=+1,483,117.95, worst_forecast=P_E_hat
  20250225: objective_diff=+1,164,157.15, worst_forecast=P_E_hat
  20250226: objective_diff=+704,807.11, worst_forecast=P_E_hat
  20250227: objective_diff=+1,747,762.42, worst_forecast=P_E_hat
  20250228: objective_diff=+1,953,746.93, worst_forecast=P_E_hat

[Optimization Model Attribution Across Periods]

============================================================
Batch Attribution Summary
============================================================

[Objective Difference Statistics]
  Mean: +1465054.56
  Standard deviation: 579251.51
  Max: +2753007.95
  Min: +311977.50

[Batch Forecast Bias Summary]
  P_E_hat: avg_MAE=38.04, avg_RMSE=43.43, avg_MBE=-34.90, normal_ratio=0.18, heavy_tail_ratio=0.96, worst_grade=INVALID

[Pooled Forecast-vs-Actual Statistical Analysis Across All Periods]

[Forecast Error Statistics]
  P_E_hat: MAE=38.04, bias=-34.90, MAPE=104.7%

[Forecast-vs-Actual Bias Statistical Analysis]
  Features analyzed: 1
  Worst feature by RMSE: P_E_hat (RMSE=44.27)
  Non-normal features: ['P_E_hat']
  Heavy-tail features: ['P_E_hat']
  Unreliable features: ['P_E_hat']
  Showing top 1 of 1 feature bias reports

  [Feature] P_E_hat
    Accuracy: MAE=38.04, RMSE=44.27, MAPE=104.66%, MBE=-34.90, R2=0.951
    Distribution: std=27.23, skew=+0.12, kurtosis=+3.06, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-79.98, P50=-34.64, P95=5.58, heavy_tail=True (extreme_ratio=18.08%)
    Temporal: serial_corr=True, trend=退化 (+82.60)
    Conditional: high_vol_mape=0.00%, calm_mape=104.66%, direction_acc=77.46%
    Usability: INVALID | The forecast is invalid and the arbitrage logic cannot be trusted. | Recommended action: Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.

[Batch Summary Rows]

  Period: 20250201
    objective_pred: 430821
    objective_true: 2.40073e+06
    objective_diff: 1.96991e+06
    objective_diff_pct: 457.25
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 52.25
    overall_diagnosis: P_E_hat has the largest systematic bias (-50.86) and is the main trigger of constraint sensitivity

  Period: 20250202
    objective_pred: 319750
    objective_true: 1.91255e+06
    objective_diff: 1.5928e+06
    objective_diff_pct: 498.14
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 43.36
    overall_diagnosis: P_E_hat has the largest systematic bias (-42.94) and is the main trigger of constraint sensitivity

  Period: 20250203
    objective_pred: 1.71412e+06
    objective_true: 4.46713e+06
    objective_diff: 2.75301e+06
    objective_diff_pct: 160.61
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 50.98
    overall_diagnosis: P_E_hat has the largest systematic bias (-50.98) and is the main trigger of constraint sensitivity

  Period: 20250204
    objective_pred: 7.1818e+06
    objective_true: 7.86246e+06
    objective_diff: 680666
    objective_diff_pct: 9.48
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 28.11
    overall_diagnosis: P_E_hat has the largest systematic bias (-12.30) and is the main trigger of constraint sensitivity

  Period: 20250205
    objective_pred: 1.21181e+07
    objective_true: 1.40224e+07
    objective_diff: 1.90428e+06
    objective_diff_pct: 15.71
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 42.26
    overall_diagnosis: P_E_hat has the largest systematic bias (-31.22) and is the main trigger of constraint sensitivity

  Period: 20250206
    objective_pred: 4.76113e+06
    objective_true: 6.66715e+06
    objective_diff: 1.90602e+06
    objective_diff_pct: 40.03
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 44.41
    overall_diagnosis: P_E_hat has the largest systematic bias (-35.78) and is the main trigger of constraint sensitivity

  Period: 20250207
    objective_pred: 2.99904e+06
    objective_true: 5.45999e+06
    objective_diff: 2.46095e+06
    objective_diff_pct: 82.06
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 52.37
    overall_diagnosis: P_E_hat has the largest systematic bias (-47.95) and is the main trigger of constraint sensitivity

  Period: 20250208
    objective_pred: 4.24348e+06
    objective_true: 6.13411e+06
    objective_diff: 1.89063e+06
    objective_diff_pct: 44.55
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 41.71
    overall_diagnosis: P_E_hat has the largest systematic bias (-41.07) and is the main trigger of constraint sensitivity

  Period: 20250209
    objective_pred: -0
    objective_true: 907472
    objective_diff: 907472
    objective_diff_pct: 9.07472e+13
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 28.13
    overall_diagnosis: P_E_hat has the largest systematic bias (-27.00) and is the main trigger of constraint sensitivity

  Period: 20250210
    objective_pred: 1.21148e+06
    objective_true: 3.22095e+06
    objective_diff: 2.00946e+06
    objective_diff_pct: 165.87
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 39.21
    overall_diagnosis: P_E_hat has the largest systematic bias (-36.42) and is the main trigger of constraint sensitivity

  Period: 20250211
    objective_pred: 1.8489e+06
    objective_true: 3.14979e+06
    objective_diff: 1.3009e+06
    objective_diff_pct: 70.36
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 32.21
    overall_diagnosis: P_E_hat has the largest systematic bias (-26.70) and is the main trigger of constraint sensitivity

  Period: 20250212
    objective_pred: 2.07801e+06
    objective_true: 4.05649e+06
    objective_diff: 1.97848e+06
    objective_diff_pct: 95.21
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 37.2
    overall_diagnosis: P_E_hat has the largest systematic bias (-36.24) and is the main trigger of constraint sensitivity

  Period: 20250213
    objective_pred: 1.35755e+06
    objective_true: 2.49007e+06
    objective_diff: 1.13252e+06
    objective_diff_pct: 83.42
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 29.11
    overall_diagnosis: P_E_hat has the largest systematic bias (-23.71) and is the main trigger of constraint sensitivity

  Period: 20250214
    objective_pred: 1.84552e+06
    objective_true: 3.68163e+06
    objective_diff: 1.83612e+06
    objective_diff_pct: 99.49
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 34.21
    overall_diagnosis: P_E_hat has the largest systematic bias (-30.52) and is the main trigger of constraint sensitivity

  Period: 20250215
    objective_pred: 183148
    objective_true: 1.64512e+06
    objective_diff: 1.46198e+06
    objective_diff_pct: 798.25
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 36.59
    overall_diagnosis: P_E_hat has the largest systematic bias (-35.87) and is the main trigger of constraint sensitivity

  Period: 20250216
    objective_pred: -0
    objective_true: 1.31902e+06
    objective_diff: 1.31902e+06
    objective_diff_pct: 1.31902e+14
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 49.87
    overall_diagnosis: P_E_hat has the largest systematic bias (-48.73) and is the main trigger of constraint sensitivity

  Period: 20250217
    objective_pred: 508213
    objective_true: 1.72132e+06
    objective_diff: 1.21311e+06
    objective_diff_pct: 238.7
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 38.23
    overall_diagnosis: P_E_hat has the largest systematic bias (-33.98) and is the main trigger of constraint sensitivity

  Period: 20250218
    objective_pred: 605239
    objective_true: 2.13625e+06
    objective_diff: 1.53101e+06
    objective_diff_pct: 252.96
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 41.55
    overall_diagnosis: P_E_hat has the largest systematic bias (-39.73) and is the main trigger of constraint sensitivity

  Period: 20250219
    objective_pred: 101663
    objective_true: 1.51698e+06
    objective_diff: 1.41532e+06
    objective_diff_pct: 1392.16
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 39.18
    overall_diagnosis: P_E_hat has the largest systematic bias (-39.11) and is the main trigger of constraint sensitivity

  Period: 20250220
    objective_pred: -0
    objective_true: 311978
    objective_diff: 311978
    objective_diff_pct: 3.11978e+13
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 33.82
    overall_diagnosis: P_E_hat has the largest systematic bias (-33.82) and is the main trigger of constraint sensitivity

  Period: 20250221
    objective_pred: -0
    objective_true: 756228
    objective_diff: 756228
    objective_diff_pct: 7.56228e+13
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 21.39
    overall_diagnosis: P_E_hat has the largest systematic bias (-20.40) and is the main trigger of constraint sensitivity

  Period: 20250222
    objective_pred: -0
    objective_true: 646011
    objective_diff: 646011
    objective_diff_pct: 6.46011e+13
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 29.56
    overall_diagnosis: P_E_hat has the largest systematic bias (-27.77) and is the main trigger of constraint sensitivity

  Period: 20250223
    objective_pred: -0
    objective_true: 990061
    objective_diff: 990061
    objective_diff_pct: 9.90061e+13
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 41.58
    overall_diagnosis: P_E_hat has the largest systematic bias (-40.21) and is the main trigger of constraint sensitivity

  Period: 20250224
    objective_pred: 198564
    objective_true: 1.68168e+06
    objective_diff: 1.48312e+06
    objective_diff_pct: 746.92
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 40.45
    overall_diagnosis: P_E_hat has the largest systematic bias (-39.04) and is the main trigger of constraint sensitivity

  Period: 20250225
    objective_pred: 179423
    objective_true: 1.34358e+06
    objective_diff: 1.16416e+06
    objective_diff_pct: 648.83
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 33.37
    overall_diagnosis: P_E_hat has the largest systematic bias (-33.37) and is the main trigger of constraint sensitivity

  Period: 20250226
    objective_pred: 1.16789e+06
    objective_true: 1.87269e+06
    objective_diff: 704807
    objective_diff_pct: 60.35
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 25.13
    overall_diagnosis: P_E_hat has the largest systematic bias (-18.64) and is the main trigger of constraint sensitivity

  Period: 20250227
    objective_pred: 2.33224e+06
    objective_true: 4.08e+06
    objective_diff: 1.74776e+06
    objective_diff_pct: 74.94
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 35.24
    overall_diagnosis: P_E_hat has the largest systematic bias (-33.65) and is the main trigger of constraint sensitivity

  Period: 20250228
    objective_pred: 1.93674e+06
    objective_true: 3.89049e+06
    objective_diff: 1.95375e+06
    objective_diff_pct: 100.88
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 43.69
    overall_diagnosis: P_E_hat has the largest systematic bias (-39.32) and is the main trigger of constraint sensitivity

============================================================
