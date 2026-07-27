
============================================================
Batch Forecast Statistical Analysis Report
============================================================

[Included Periods]
  Successful periods used for pooled forecast statistics: 10

[Pooled Forecast-vs-Actual Statistical Analysis Across All Periods]

[Forecast Error Statistics]
  f_PV_DA: MAE=0.05, bias=+0.05, MAPE=19.3%
  f_PV_RT: MAE=0.01, bias=+0.01, MAPE=2.7%
  lambda_DA: MAE=94.48, bias=+75.07, MAPE=259.6%
  lambda_RT: MAE=34.23, bias=+21.16, MAPE=103.3%

[Forecast-vs-Actual Bias Statistical Analysis]
  Features analyzed: 4
  Worst feature by RMSE: lambda_DA (RMSE=130.09)
  Non-normal features: ['f_PV_DA', 'f_PV_RT', 'lambda_DA']
  Heavy-tail features: ['f_PV_DA', 'f_PV_RT', 'lambda_DA', 'lambda_RT']
  Unreliable features: ['f_PV_DA', 'lambda_DA', 'lambda_RT']
  Showing top 4 of 4 feature bias reports

  [Feature] lambda_DA
    Accuracy: MAE=94.48, RMSE=130.09, MAPE=259.57%, MBE=+75.07, R2=-159.683
    Distribution: std=106.25, skew=+1.22, kurtosis=+3.62, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-58.50, P50=61.30, P95=254.16, heavy_tail=True (extreme_ratio=8.75%)
    Temporal: serial_corr=True, trend=改善 (-142.48)
    Conditional: high_vol_mape=0.00%, calm_mape=259.57%, direction_acc=49.58%
    Usability: INVALID | The forecast is invalid and the arbitrage logic cannot be trusted. | Recommended action: Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.

  [Feature] lambda_RT
    Accuracy: MAE=34.23, RMSE=42.81, MAPE=103.33%, MBE=+21.16, R2=-5.964
    Distribution: std=37.21, skew=-0.09, kurtosis=+0.30, Shapiro-Wilk检验 p=0.6345, normal=True
    Quantiles: P5=-38.69, P50=20.58, P95=82.89, heavy_tail=True (extreme_ratio=8.75%)
    Temporal: serial_corr=True, trend=改善 (-55.78)
    Conditional: high_vol_mape=0.00%, calm_mape=103.33%, direction_acc=50.62%
    Usability: INVALID | The forecast is invalid and the arbitrage logic cannot be trusted. | Recommended action: Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.

  [Feature] f_PV_DA
    Accuracy: MAE=0.05, RMSE=0.08, MAPE=38.55%, MBE=+0.05, R2=0.856
    Distribution: std=0.07, skew=+0.86, kurtosis=-0.62, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=0.00, P50=0.00, P95=0.18, heavy_tail=True (extreme_ratio=17.92%)
    Temporal: serial_corr=True, trend=退化 (+4.24)
    Conditional: high_vol_mape=0.00%, calm_mape=19.27%, direction_acc=96.25%
    Usability: INVALID | The forecast is invalid, so constraint thresholds cannot be built reliably. | Recommended action: Switch to robust or interval-based constraints.

  [Feature] f_PV_RT
    Accuracy: MAE=0.01, RMSE=0.02, MAPE=5.19%, MBE=+0.01, R2=0.995
    Distribution: std=0.01, skew=+1.32, kurtosis=+1.33, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=0.00, P50=0.00, P95=0.04, heavy_tail=True (extreme_ratio=12.92%)
    Temporal: serial_corr=True, trend=稳定 (-0.92)
    Conditional: high_vol_mape=0.00%, calm_mape=2.70%, direction_acc=98.96%
    Usability: RELIABLE | Forecast accuracy satisfies the requirement for a constraint threshold baseline. | Recommended action: Can be used directly to build constraints.

============================================================
