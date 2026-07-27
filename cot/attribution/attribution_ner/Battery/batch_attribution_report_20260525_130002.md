
============================================================
Batch Attribution Analysis Report
============================================================

[Per-Period Objective Summary] (28 periods)
  20250201: objective_diff=-4,599.95, worst_forecast=P_E_hat
  20250202: objective_diff=-868.04, worst_forecast=P_E_hat
  20250203: objective_diff=+2,724.73, worst_forecast=P_E_hat
  20250204: objective_diff=-1,030.20, worst_forecast=P_E_hat
  20250205: objective_diff=+4,901.55, worst_forecast=P_E_hat
  20250206: objective_diff=-6,971.93, worst_forecast=P_E_hat
  20250207: objective_diff=-1,431.23, worst_forecast=P_E_hat
  20250208: objective_diff=-1,181.87, worst_forecast=P_E_hat
  20250209: objective_diff=-4,017.08, worst_forecast=P_E_hat
  20250210: objective_diff=+2,137.65, worst_forecast=P_E_hat
  20250211: objective_diff=-3,677.91, worst_forecast=P_E_hat
  20250212: objective_diff=-860.92, worst_forecast=P_E_hat
  20250213: objective_diff=-1,565.09, worst_forecast=P_E_hat
  20250214: objective_diff=-2,855.61, worst_forecast=P_E_hat
  20250215: objective_diff=-3,089.46, worst_forecast=P_E_hat
  20250216: objective_diff=-10,519.08, worst_forecast=P_E_hat
  20250217: objective_diff=-7,324.99, worst_forecast=P_E_hat
  20250218: objective_diff=-6,614.97, worst_forecast=P_E_hat
  20250219: objective_diff=-4,425.46, worst_forecast=P_E_hat
  20250220: objective_diff=-3,801.87, worst_forecast=P_E_hat
  20250221: objective_diff=-1,441.78, worst_forecast=P_E_hat
  20250222: objective_diff=-4,991.56, worst_forecast=P_E_hat
  20250223: objective_diff=-6,362.41, worst_forecast=P_E_hat
  20250224: objective_diff=-3,063.24, worst_forecast=P_E_hat
  20250225: objective_diff=-4,834.18, worst_forecast=P_E_hat
  20250226: objective_diff=-4,527.07, worst_forecast=P_E_hat
  20250227: objective_diff=-2,262.63, worst_forecast=P_E_hat
  20250228: objective_diff=-3,218.76, worst_forecast=P_E_hat

[Optimization Model Attribution Across Periods]

============================================================
Batch Attribution Summary
============================================================

[Objective Difference Statistics]
  Mean: -3063.33
  Standard deviation: 3203.89
  Max: +4901.55
  Min: -10519.08

[Batch Forecast Bias Summary]
  P_E_hat: avg_MAE=38.04, avg_RMSE=43.43, avg_MBE=-34.90, normal_ratio=0.18, heavy_tail_ratio=0.96, 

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

============================================================
