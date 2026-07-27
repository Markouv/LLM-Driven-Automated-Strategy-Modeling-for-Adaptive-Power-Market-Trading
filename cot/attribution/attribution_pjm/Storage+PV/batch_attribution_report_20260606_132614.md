
============================================================
Batch Forecast Statistical Analysis Report
============================================================

[Included Periods]
  Successful periods used for pooled forecast statistics: 10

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

============================================================
