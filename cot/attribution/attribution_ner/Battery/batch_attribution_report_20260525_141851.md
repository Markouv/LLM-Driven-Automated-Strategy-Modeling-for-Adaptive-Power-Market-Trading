
============================================================
Batch Attribution Analysis Report
============================================================

[Per-Period Objective Summary] (30 periods)
  20251101: objective_diff=-3,580.17, worst_forecast=P_E_hat
  20251102: objective_diff=-3,257.45, worst_forecast=P_E_hat
  20251103: objective_diff=+2,811.41, worst_forecast=P_E_hat
  20251104: objective_diff=-2,041.81, worst_forecast=P_E_hat
  20251105: objective_diff=-5,730.17, worst_forecast=P_E_hat
  20251106: objective_diff=-2,776.61, worst_forecast=P_E_hat
  20251107: objective_diff=-1,606.26, worst_forecast=P_E_hat
  20251108: objective_diff=-216.34, worst_forecast=P_E_hat
  20251109: objective_diff=-3,671.69, worst_forecast=P_E_hat
  20251110: objective_diff=-4,620.58, worst_forecast=P_E_hat
  20251111: objective_diff=-3,782.70, worst_forecast=P_E_hat
  20251112: objective_diff=-2,310.01, worst_forecast=P_E_hat
  20251113: objective_diff=-2,427.72, worst_forecast=P_E_hat
  20251114: objective_diff=+697.49, worst_forecast=P_E_hat
  20251115: objective_diff=-2,843.26, worst_forecast=P_E_hat
  20251116: objective_diff=+1,800.10, worst_forecast=P_E_hat
  20251117: objective_diff=-3,304.79, worst_forecast=P_E_hat
  20251118: objective_diff=+14.79, worst_forecast=P_E_hat
  20251119: objective_diff=+902.88, worst_forecast=P_E_hat
  20251120: objective_diff=-402.98, worst_forecast=P_E_hat
  20251121: objective_diff=+484.25, worst_forecast=P_E_hat
  20251122: objective_diff=+814.52, worst_forecast=P_E_hat
  20251123: objective_diff=-1,835.00, worst_forecast=P_E_hat
  20251124: objective_diff=+15.68, worst_forecast=P_E_hat
  20251125: objective_diff=-2,393.82, worst_forecast=P_E_hat
  20251126: objective_diff=-1,166.97, worst_forecast=P_E_hat
  20251127: objective_diff=-2,845.14, worst_forecast=P_E_hat
  20251128: objective_diff=-103.72, worst_forecast=P_E_hat
  20251129: objective_diff=-596.64, worst_forecast=P_E_hat
  20251130: objective_diff=-3,069.90, worst_forecast=P_E_hat

[Optimization Model Attribution Across Periods]

============================================================
Batch Attribution Summary
============================================================

[Objective Difference Statistics]
  Mean: -1568.09
  Standard deviation: 2019.13
  Max: +2811.41
  Min: -5730.17

[Batch Forecast Bias Summary]
  P_E_hat: avg_MAE=17.43, avg_RMSE=22.53, avg_MBE=-7.39, normal_ratio=0.23, heavy_tail_ratio=0.93, 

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

============================================================
