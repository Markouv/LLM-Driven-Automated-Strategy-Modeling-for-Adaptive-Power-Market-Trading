
============================================================
Batch Forecast Statistical Analysis Report
============================================================

[Included Periods]
  Successful periods used for pooled forecast statistics: 10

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

============================================================
