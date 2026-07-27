
============================================================
Batch Forecast Statistical Analysis Report
============================================================

[Included Periods]
  Successful periods used for pooled forecast statistics: 12

[Pooled Forecast-vs-Actual Statistical Analysis Across All Periods]

[Forecast Error Statistics]
  f_PV_DA: MAE=0.04, bias=+0.03, MAPE=11.3%
  f_PV_RT: MAE=0.01, bias=-0.00, MAPE=2.4%
  lambda_DA: MAE=69.50, bias=-48.40, MAPE=124.2%
  lambda_RT: MAE=30.30, bias=-25.57, MAPE=65.9%

[Forecast-vs-Actual Bias Statistical Analysis]
  Features analyzed: 4
  Worst feature by RMSE: lambda_DA (RMSE=84.32)
  Non-normal features: ['f_PV_DA', 'f_PV_RT', 'lambda_DA', 'lambda_RT']
  Heavy-tail features: ['f_PV_DA', 'f_PV_RT', 'lambda_DA', 'lambda_RT']
  Unreliable features: ['f_PV_DA', 'lambda_DA', 'lambda_RT']
  Showing top 4 of 4 feature bias reports

  [Feature] lambda_DA
    Accuracy: MAE=69.50, RMSE=84.32, MAPE=124.24%, MBE=-48.40, R2=-1.399
    Distribution: std=69.04, skew=+1.18, kurtosis=+3.62, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-136.06, P50=-54.07, P95=75.51, heavy_tail=True (extreme_ratio=7.64%)
    Temporal: serial_corr=False, trend=改善 (-36.68)
    Conditional: high_vol_mape=0.00%, calm_mape=124.24%, direction_acc=86.46%
    Usability: INVALID | The forecast is invalid and the arbitrage logic cannot be trusted. | Recommended action: Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.

  [Feature] lambda_RT
    Accuracy: MAE=30.30, RMSE=37.03, MAPE=65.87%, MBE=-25.57, R2=0.897
    Distribution: std=26.78, skew=+0.04, kurtosis=+1.24, Shapiro-Wilk检验 p=0.0007, normal=False
    Quantiles: P5=-70.28, P50=-25.69, P95=17.42, heavy_tail=True (extreme_ratio=13.37%)
    Temporal: serial_corr=False, trend=改善 (-15.63)
    Conditional: high_vol_mape=0.00%, calm_mape=65.87%, direction_acc=90.97%
    Usability: INVALID | The forecast is invalid and the arbitrage logic cannot be trusted. | Recommended action: Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.

  [Feature] f_PV_DA
    Accuracy: MAE=0.04, RMSE=0.07, MAPE=19.12%, MBE=+0.03, R2=0.941
    Distribution: std=0.06, skew=+1.06, kurtosis=+1.26, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-0.02, P50=0.00, P95=0.18, heavy_tail=True (extreme_ratio=12.85%)
    Temporal: serial_corr=True, trend=稳定 (+1.12)
    Conditional: high_vol_mape=0.00%, calm_mape=11.29%, direction_acc=96.88%
    Usability: UNRELIABLE | Forecast error may trigger constraints incorrectly. | Recommended action: Use conservative constraints and add a 15% safety margin.

  [Feature] f_PV_RT
    Accuracy: MAE=0.01, RMSE=0.01, MAPE=3.95%, MBE=-0.00, R2=0.999
    Distribution: std=0.01, skew=-0.27, kurtosis=+6.54, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-0.02, P50=0.00, P95=0.02, heavy_tail=True (extreme_ratio=7.99%)
    Temporal: serial_corr=False, trend=稳定 (-0.55)
    Conditional: high_vol_mape=0.00%, calm_mape=2.41%, direction_acc=99.83%
    Usability: RELIABLE | Forecast accuracy satisfies the requirement for a constraint threshold baseline. | Recommended action: Can be used directly to build constraints.

============================================================
