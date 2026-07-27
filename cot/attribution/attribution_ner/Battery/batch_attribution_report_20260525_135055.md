
============================================================
Batch Attribution Analysis Report
============================================================

[Per-Period Objective Summary] (30 periods)
  20250601: objective_diff=-146,926.89, worst_forecast=P_E_hat
  20250602: objective_diff=-154,820.95, worst_forecast=P_E_hat
  20250603: objective_diff=-33,702.97, worst_forecast=P_E_hat
  20250604: objective_diff=-133,585.77, worst_forecast=P_E_hat
  20250605: objective_diff=-178,597.21, worst_forecast=P_E_hat
  20250606: objective_diff=-89,403.62, worst_forecast=P_E_hat
  20250607: objective_diff=-15,186.92, worst_forecast=P_E_hat
  20250608: objective_diff=-81,778.20, worst_forecast=P_E_hat
  20250609: objective_diff=-80,986.29, worst_forecast=P_E_hat
  20250610: objective_diff=-170,525.64, worst_forecast=P_E_hat
  20250611: objective_diff=-47,414.41, worst_forecast=P_E_hat
  20250612: objective_diff=-128,573.61, worst_forecast=P_E_hat
  20250613: objective_diff=-94,083.21, worst_forecast=P_E_hat
  20250614: objective_diff=-200,651.13, worst_forecast=P_E_hat
  20250615: objective_diff=-8,732.20, worst_forecast=P_E_hat
  20250616: objective_diff=-38,640.89, worst_forecast=P_E_hat
  20250617: objective_diff=-120,332.95, worst_forecast=P_E_hat
  20250618: objective_diff=-253,695.75, worst_forecast=P_E_hat
  20250619: objective_diff=-137,518.84, worst_forecast=P_E_hat
  20250620: objective_diff=-182,038.69, worst_forecast=P_E_hat
  20250621: objective_diff=-174,088.01, worst_forecast=P_E_hat
  20250622: objective_diff=-249,280.79, worst_forecast=P_E_hat
  20250623: objective_diff=-300,475.39, worst_forecast=P_E_hat
  20250624: objective_diff=-136,112.64, worst_forecast=P_E_hat
  20250625: objective_diff=-215,042.70, worst_forecast=P_E_hat
  20250626: objective_diff=-102,624.16, worst_forecast=P_E_hat
  20250627: objective_diff=-247,219.67, worst_forecast=P_E_hat
  20250628: objective_diff=-169,721.34, worst_forecast=P_E_hat
  20250629: objective_diff=-75,367.24, worst_forecast=P_E_hat
  20250630: objective_diff=-251,453.72, worst_forecast=P_E_hat

[Optimization Model Attribution Across Periods]

============================================================
Batch Attribution Summary
============================================================

[Objective Difference Statistics]
  Mean: -140619.39
  Standard deviation: 76786.50
  Max: -8732.20
  Min: -300475.39

[Batch Forecast Bias Summary]
  P_E_hat: avg_MAE=237.56, avg_RMSE=813.54, avg_MBE=+110.43, normal_ratio=0.00, heavy_tail_ratio=1.00, 

[Pooled Forecast-vs-Actual Statistical Analysis Across All Periods]

[Forecast Error Statistics]
  P_E_hat: MAE=237.56, bias=+110.43, MAPE=131.7%

[Forecast-vs-Actual Bias Statistical Analysis]
  Features analyzed: 1
  Worst feature by RMSE: P_E_hat (RMSE=927.74)
  Non-normal features: ['P_E_hat']
  Heavy-tail features: ['P_E_hat']
  Unreliable features: ['P_E_hat']
  Showing top 1 of 1 feature bias reports

  [Feature] P_E_hat
    Accuracy: MAE=237.56, RMSE=927.74, MAPE=131.69%, MBE=+110.43, R2=0.256
    Distribution: std=921.14, skew=+2.10, kurtosis=+28.44, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-45.33, P50=14.25, P95=562.99, heavy_tail=True (extreme_ratio=4.79%)
    Temporal: serial_corr=True, trend=改善 (-23.78)
    Conditional: high_vol_mape=0.00%, calm_mape=131.69%, direction_acc=91.88%
    Usability: INVALID | The forecast is invalid and the arbitrage logic cannot be trusted. | Recommended action: Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.

============================================================
