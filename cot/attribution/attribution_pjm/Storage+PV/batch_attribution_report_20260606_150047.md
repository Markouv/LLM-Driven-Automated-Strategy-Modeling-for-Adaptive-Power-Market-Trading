
============================================================
Batch Forecast Statistical Analysis Report
============================================================

[Included Periods]
  Successful periods used for pooled forecast statistics: 16

[Pooled Forecast-vs-Actual Statistical Analysis Across All Periods]

[Forecast Error Statistics]
  f_PV_DA: MAE=0.04, bias=+0.04, MAPE=17.6%
  f_PV_RT: MAE=0.01, bias=+0.01, MAPE=6.8%
  lambda_DA: MAE=48.08, bias=+3.99, MAPE=106.6%
  lambda_RT: MAE=24.26, bias=-4.53, MAPE=56.3%

[Forecast-vs-Actual Bias Statistical Analysis]
  Features analyzed: 4
  Worst feature by RMSE: lambda_DA (RMSE=63.07)
  Non-normal features: ['f_PV_DA', 'f_PV_RT', 'lambda_DA', 'lambda_RT']
  Heavy-tail features: ['f_PV_DA', 'f_PV_RT', 'lambda_DA']
  Unreliable features: ['f_PV_DA', 'f_PV_RT', 'lambda_DA', 'lambda_RT']
  Showing top 4 of 4 feature bias reports

  [Feature] lambda_DA
    Accuracy: MAE=48.08, RMSE=63.07, MAPE=106.57%, MBE=+3.99, R2=-0.996
    Distribution: std=62.95, skew=+1.01, kurtosis=+2.04, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-76.99, P50=-2.80, P95=128.47, heavy_tail=True (extreme_ratio=5.47%)
    Temporal: serial_corr=True, trend=改善 (-52.32)
    Conditional: high_vol_mape=0.00%, calm_mape=106.57%, direction_acc=73.96%
    Usability: INVALID | The forecast is invalid and the arbitrage logic cannot be trusted. | Recommended action: Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.

  [Feature] lambda_RT
    Accuracy: MAE=24.26, RMSE=30.30, MAPE=56.28%, MBE=-4.53, R2=0.972
    Distribution: std=29.96, skew=+0.32, kurtosis=+0.36, Shapiro-Wilk检验 p=0.0014, normal=False
    Quantiles: P5=-51.66, P50=-6.57, P95=46.63, heavy_tail=False (extreme_ratio=3.91%)
    Temporal: serial_corr=True, trend=改善 (-24.75)
    Conditional: high_vol_mape=0.00%, calm_mape=56.28%, direction_acc=89.84%
    Usability: INVALID | The forecast is invalid and the arbitrage logic cannot be trusted. | Recommended action: Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.

  [Feature] f_PV_DA
    Accuracy: MAE=0.04, RMSE=0.07, MAPE=27.64%, MBE=+0.04, R2=0.925
    Distribution: std=0.06, skew=+1.14, kurtosis=+0.44, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-0.00, P50=0.00, P95=0.18, heavy_tail=True (extreme_ratio=14.58%)
    Temporal: serial_corr=True, trend=退化 (+2.50)
    Conditional: high_vol_mape=0.00%, calm_mape=17.63%, direction_acc=95.83%
    Usability: INVALID | The forecast is invalid, so constraint thresholds cannot be built reliably. | Recommended action: Switch to robust or interval-based constraints.

  [Feature] f_PV_RT
    Accuracy: MAE=0.01, RMSE=0.01, MAPE=10.25%, MBE=+0.01, R2=0.997
    Distribution: std=0.01, skew=+1.35, kurtosis=+2.92, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-0.00, P50=0.00, P95=0.03, heavy_tail=True (extreme_ratio=10.29%)
    Temporal: serial_corr=True, trend=稳定 (-1.71)
    Conditional: high_vol_mape=0.00%, calm_mape=6.75%, direction_acc=98.96%
    Usability: UNRELIABLE | Forecast error may trigger constraints incorrectly. | Recommended action: Use conservative constraints and add a 15% safety margin.

============================================================
