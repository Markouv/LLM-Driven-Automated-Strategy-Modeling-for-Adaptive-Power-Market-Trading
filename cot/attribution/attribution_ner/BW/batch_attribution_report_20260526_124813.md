
============================================================
Batch Attribution Analysis Report
============================================================

[Per-Period Objective Summary] (31 periods)
  20250701: objective_diff=+640,925.65, worst_forecast=P_E_hat
  20250702: objective_diff=+840,425.06, worst_forecast=P_E_hat
  20250703: objective_diff=-1,342,828.60, worst_forecast=P_E_hat
  20250704: objective_diff=+294,929.74, worst_forecast=P_E_hat
  20250705: objective_diff=+1,080,809.57, worst_forecast=P_E_hat
  20250706: objective_diff=-2,672.96, worst_forecast=P_E_hat
  20250707: objective_diff=+97,374.65, worst_forecast=P_E_hat
  20250708: objective_diff=+1,289,520.16, worst_forecast=P_E_hat
  20250709: objective_diff=+1,321,699.03, worst_forecast=P_E_hat
  20250710: objective_diff=+622,160.39, worst_forecast=P_E_hat
  20250711: objective_diff=+21,599.85, worst_forecast=P_E_hat
  20250712: objective_diff=+1,240,722.32, worst_forecast=P_E_hat
  20250713: objective_diff=+1,353,171.15, worst_forecast=P_E_hat
  20250714: objective_diff=-393,299.69, worst_forecast=P_E_hat
  20250715: objective_diff=+618,242.12, worst_forecast=P_E_hat
  20250716: objective_diff=+532,397.38, worst_forecast=P_E_hat
  20250717: objective_diff=-366,651.81, worst_forecast=P_E_hat
  20250718: objective_diff=+1,513,935.86, worst_forecast=P_E_hat
  20250719: objective_diff=+1,593,341.62, worst_forecast=P_E_hat
  20250720: objective_diff=+1,505,855.25, worst_forecast=P_E_hat
  20250721: objective_diff=+749,315.97, worst_forecast=P_E_hat
  20250722: objective_diff=+738,391.65, worst_forecast=P_E_hat
  20250723: objective_diff=+915,615.79, worst_forecast=P_E_hat
  20250724: objective_diff=+1,171,933.83, worst_forecast=P_E_hat
  20250725: objective_diff=+1,037,085.64, worst_forecast=P_E_hat
  20250726: objective_diff=+865,705.22, worst_forecast=P_E_hat
  20250727: objective_diff=+526,385.11, worst_forecast=P_E_hat
  20250728: objective_diff=+797,514.29, worst_forecast=P_E_hat
  20250729: objective_diff=+113,351.70, worst_forecast=P_E_hat
  20250730: objective_diff=+539,512.61, worst_forecast=P_E_hat
  20250731: objective_diff=-236,502.61, worst_forecast=P_E_hat

[Optimization Model Attribution Across Periods]

============================================================
Batch Attribution Summary
============================================================

[Objective Difference Statistics]
  Mean: +634837.61
  Standard deviation: 666549.74
  Max: +1593341.62
  Min: -1342828.60

[Batch Forecast Bias Summary]
  P_E_hat: avg_MAE=29.85, avg_RMSE=38.86, avg_MBE=-15.07, normal_ratio=0.23, heavy_tail_ratio=0.87, worst_grade=INVALID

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
    objective_pred: 8.02619e+06
    objective_true: 8.66711e+06
    objective_diff: 640926
    objective_diff_pct: 7.99
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 40.71
    overall_diagnosis: P_E_hat has the largest systematic bias (-10.08) and is the main trigger of constraint sensitivity

  Period: 20250702
    objective_pred: 3.53466e+06
    objective_true: 4.37508e+06
    objective_diff: 840425
    objective_diff_pct: 23.78
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 33.9
    overall_diagnosis: P_E_hat has the largest systematic bias (-16.35) and is the main trigger of constraint sensitivity

  Period: 20250703
    objective_pred: 7.86466e+06
    objective_true: 6.52183e+06
    objective_diff: -1.34283e+06
    objective_diff_pct: -17.07
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 46.1
    overall_diagnosis: P_E_hat has the largest systematic bias (+19.89) and is the main trigger of constraint sensitivity

  Period: 20250704
    objective_pred: 5.72088e+06
    objective_true: 6.01581e+06
    objective_diff: 294930
    objective_diff_pct: 5.16
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 35.79
    overall_diagnosis: P_E_hat has the largest systematic bias (-9.59) and is the main trigger of constraint sensitivity

  Period: 20250705
    objective_pred: 2.01637e+06
    objective_true: 3.09718e+06
    objective_diff: 1.08081e+06
    objective_diff_pct: 53.6
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 28.3
    overall_diagnosis: P_E_hat has the largest systematic bias (-18.72) and is the main trigger of constraint sensitivity

  Period: 20250706
    objective_pred: 2.83897e+06
    objective_true: 2.8363e+06
    objective_diff: -2672.96
    objective_diff_pct: -0.09
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 22.89
    overall_diagnosis: P_E_hat has the largest systematic bias (-3.95) and is the main trigger of constraint sensitivity

  Period: 20250707
    objective_pred: 3.90146e+06
    objective_true: 3.99883e+06
    objective_diff: 97374.6
    objective_diff_pct: 2.5
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 31.87
    overall_diagnosis: P_E_hat has the largest systematic bias (-3.89) and is the main trigger of constraint sensitivity

  Period: 20250708
    objective_pred: 1.99135e+06
    objective_true: 3.28087e+06
    objective_diff: 1.28952e+06
    objective_diff_pct: 64.76
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 27.91
    overall_diagnosis: P_E_hat has the largest systematic bias (-24.79) and is the main trigger of constraint sensitivity

  Period: 20250709
    objective_pred: 1.11596e+06
    objective_true: 2.43766e+06
    objective_diff: 1.3217e+06
    objective_diff_pct: 118.44
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 32.06
    overall_diagnosis: P_E_hat has the largest systematic bias (-30.65) and is the main trigger of constraint sensitivity

  Period: 20250710
    objective_pred: 967927
    objective_true: 1.59009e+06
    objective_diff: 622160
    objective_diff_pct: 64.28
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 28.16
    overall_diagnosis: P_E_hat has the largest systematic bias (-18.70) and is the main trigger of constraint sensitivity

  Period: 20250711
    objective_pred: 1.50369e+06
    objective_true: 1.52529e+06
    objective_diff: 21599.8
    objective_diff_pct: 1.44
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 23.49
    overall_diagnosis: P_E_hat has the largest systematic bias (-7.41) and is the main trigger of constraint sensitivity

  Period: 20250712
    objective_pred: 1.42454e+06
    objective_true: 2.66526e+06
    objective_diff: 1.24072e+06
    objective_diff_pct: 87.1
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 23.58
    overall_diagnosis: P_E_hat has the largest systematic bias (-23.45) and is the main trigger of constraint sensitivity

  Period: 20250713
    objective_pred: 139721
    objective_true: 1.49289e+06
    objective_diff: 1.35317e+06
    objective_diff_pct: 968.48
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 32.43
    overall_diagnosis: P_E_hat has the largest systematic bias (-32.01) and is the main trigger of constraint sensitivity

  Period: 20250714
    objective_pred: 2.7542e+06
    objective_true: 2.3609e+06
    objective_diff: -393300
    objective_diff_pct: -14.28
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 30.77
    overall_diagnosis: P_E_hat has the largest systematic bias (+1.48) and is the main trigger of constraint sensitivity

  Period: 20250715
    objective_pred: 3.77438e+06
    objective_true: 4.39262e+06
    objective_diff: 618242
    objective_diff_pct: 16.38
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 28.98
    overall_diagnosis: P_E_hat has the largest systematic bias (-10.06) and is the main trigger of constraint sensitivity

  Period: 20250716
    objective_pred: 3.11393e+06
    objective_true: 3.64633e+06
    objective_diff: 532397
    objective_diff_pct: 17.1
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 23.41
    overall_diagnosis: P_E_hat has the largest systematic bias (-12.59) and is the main trigger of constraint sensitivity

  Period: 20250717
    objective_pred: 4.04701e+06
    objective_true: 3.68035e+06
    objective_diff: -366652
    objective_diff_pct: -9.06
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 34.67
    overall_diagnosis: P_E_hat has the largest systematic bias (+2.26) and is the main trigger of constraint sensitivity

  Period: 20250718
    objective_pred: 3.33684e+06
    objective_true: 4.85077e+06
    objective_diff: 1.51394e+06
    objective_diff_pct: 45.37
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 30.4
    overall_diagnosis: P_E_hat has the largest systematic bias (-26.88) and is the main trigger of constraint sensitivity

  Period: 20250719
    objective_pred: 1.04505e+06
    objective_true: 2.63839e+06
    objective_diff: 1.59334e+06
    objective_diff_pct: 152.47
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 32.82
    overall_diagnosis: P_E_hat has the largest systematic bias (-32.82) and is the main trigger of constraint sensitivity

  Period: 20250720
    objective_pred: 947010
    objective_true: 2.45287e+06
    objective_diff: 1.50586e+06
    objective_diff_pct: 159.01
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 29.09
    overall_diagnosis: P_E_hat has the largest systematic bias (-28.65) and is the main trigger of constraint sensitivity

  Period: 20250721
    objective_pred: 622096
    objective_true: 1.37141e+06
    objective_diff: 749316
    objective_diff_pct: 120.45
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 23
    overall_diagnosis: P_E_hat has the largest systematic bias (-19.26) and is the main trigger of constraint sensitivity

  Period: 20250722
    objective_pred: 383080
    objective_true: 1.12147e+06
    objective_diff: 738392
    objective_diff_pct: 192.75
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 21.58
    overall_diagnosis: P_E_hat has the largest systematic bias (-19.02) and is the main trigger of constraint sensitivity

  Period: 20250723
    objective_pred: 1.37462e+06
    objective_true: 2.29024e+06
    objective_diff: 915616
    objective_diff_pct: 66.61
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 22.95
    overall_diagnosis: P_E_hat has the largest systematic bias (-21.09) and is the main trigger of constraint sensitivity

  Period: 20250724
    objective_pred: 1.53275e+06
    objective_true: 2.70468e+06
    objective_diff: 1.17193e+06
    objective_diff_pct: 76.46
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 25.9
    overall_diagnosis: P_E_hat has the largest systematic bias (-25.04) and is the main trigger of constraint sensitivity

  Period: 20250725
    objective_pred: 929253
    objective_true: 1.96634e+06
    objective_diff: 1.03709e+06
    objective_diff_pct: 111.6
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 29.34
    overall_diagnosis: P_E_hat has the largest systematic bias (-24.23) and is the main trigger of constraint sensitivity

  Period: 20250726
    objective_pred: 702568
    objective_true: 1.56827e+06
    objective_diff: 865705
    objective_diff_pct: 123.22
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 18.92
    overall_diagnosis: P_E_hat has the largest systematic bias (-17.27) and is the main trigger of constraint sensitivity

  Period: 20250727
    objective_pred: 64498.5
    objective_true: 590884
    objective_diff: 526385
    objective_diff_pct: 816.12
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 20.36
    overall_diagnosis: P_E_hat has the largest systematic bias (-19.46) and is the main trigger of constraint sensitivity

  Period: 20250728
    objective_pred: 1.44254e+06
    objective_true: 2.24005e+06
    objective_diff: 797514
    objective_diff_pct: 55.29
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 27.2
    overall_diagnosis: P_E_hat has the largest systematic bias (-19.17) and is the main trigger of constraint sensitivity

  Period: 20250729
    objective_pred: 7.07462e+06
    objective_true: 7.18797e+06
    objective_diff: 113352
    objective_diff_pct: 1.6
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 50.82
    overall_diagnosis: P_E_hat has the largest systematic bias (-4.05) and is the main trigger of constraint sensitivity

  Period: 20250730
    objective_pred: 4.42976e+06
    objective_true: 4.96927e+06
    objective_diff: 539513
    objective_diff_pct: 12.18
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 28.76
    overall_diagnosis: P_E_hat has the largest systematic bias (-9.89) and is the main trigger of constraint sensitivity

  Period: 20250731
    objective_pred: 5.07779e+06
    objective_true: 4.84129e+06
    objective_diff: -236503
    objective_diff_pct: -4.66
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 39.22
    overall_diagnosis: P_E_hat has the largest systematic bias (-1.84) and is the main trigger of constraint sensitivity

============================================================
