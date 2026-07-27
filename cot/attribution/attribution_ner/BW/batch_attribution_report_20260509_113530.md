
============================================================
Batch Attribution Analysis Report
============================================================

[Per-Period Objective Summary] (31 periods)
  20250701: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250702: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250703: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250704: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250705: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250706: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250707: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250708: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250709: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250710: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250711: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250712: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250713: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250714: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250715: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250716: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250717: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250718: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250719: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250720: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250721: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250722: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250723: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250724: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250725: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250726: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250727: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250728: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250729: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250730: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250731: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat

[Optimization Model Attribution Across Periods]

============================================================
Batch Attribution Summary
============================================================

[High-Frequency Sensitive Constraints Across Periods] (31 periods)

[Objective Difference Statistics]
  Mean: +0.00
  Standard deviation: 0.00
  Max: +0.00
  Min: +0.00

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
    objective_pred: 6.62661e+07
    objective_true: 6.62661e+07
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 40.71
    overall_diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    top1_constraint: C10_QAS_def_BW01_t0_f0
    top1_sensitivity: 0
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: C10_QAS_def_BW01_t0_f1
    top2_sensitivity: 0
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: C10_QAS_def_BW01_t0_f2
    top3_sensitivity: 0
    top3_binding_change: 0
    top3_dual_max_change: 0

  Period: 20250702
    objective_pred: 6.62676e+07
    objective_true: 6.62676e+07
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 33.9
    overall_diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    top1_constraint: C10_QAS_def_BW01_t0_f0
    top1_sensitivity: 0
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: C10_QAS_def_BW01_t0_f1
    top2_sensitivity: 0
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: C10_QAS_def_BW01_t0_f2
    top3_sensitivity: 0
    top3_binding_change: 0
    top3_dual_max_change: 0

  Period: 20250703
    objective_pred: 6.62675e+07
    objective_true: 6.62675e+07
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 46.1
    overall_diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    top1_constraint: C10_QAS_def_BW01_t0_f0
    top1_sensitivity: 0
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: C10_QAS_def_BW01_t0_f1
    top2_sensitivity: 0
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: C10_QAS_def_BW01_t0_f2
    top3_sensitivity: 0
    top3_binding_change: 0
    top3_dual_max_change: 0

  Period: 20250704
    objective_pred: 6.6264e+07
    objective_true: 6.6264e+07
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 35.79
    overall_diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    top1_constraint: C10_QAS_def_BW01_t0_f0
    top1_sensitivity: 0
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: C10_QAS_def_BW01_t0_f1
    top2_sensitivity: 0
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: C10_QAS_def_BW01_t0_f2
    top3_sensitivity: 0
    top3_binding_change: 0
    top3_dual_max_change: 0

  Period: 20250705
    objective_pred: 6.62636e+07
    objective_true: 6.62636e+07
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 28.3
    overall_diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    top1_constraint: C10_QAS_def_BW01_t0_f0
    top1_sensitivity: 0
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: C10_QAS_def_BW01_t0_f1
    top2_sensitivity: 0
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: C10_QAS_def_BW01_t0_f2
    top3_sensitivity: 0
    top3_binding_change: 0
    top3_dual_max_change: 0

  Period: 20250706
    objective_pred: 6.62646e+07
    objective_true: 6.62646e+07
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 22.89
    overall_diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    top1_constraint: C10_QAS_def_BW01_t0_f0
    top1_sensitivity: 0
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: C10_QAS_def_BW01_t0_f1
    top2_sensitivity: 0
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: C10_QAS_def_BW01_t0_f2
    top3_sensitivity: 0
    top3_binding_change: 0
    top3_dual_max_change: 0

  Period: 20250707
    objective_pred: 6.62642e+07
    objective_true: 6.62642e+07
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 31.87
    overall_diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    top1_constraint: C10_QAS_def_BW01_t0_f0
    top1_sensitivity: 0
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: C10_QAS_def_BW01_t0_f1
    top2_sensitivity: 0
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: C10_QAS_def_BW01_t0_f2
    top3_sensitivity: 0
    top3_binding_change: 0
    top3_dual_max_change: 0

  Period: 20250708
    objective_pred: 6.62644e+07
    objective_true: 6.62644e+07
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 27.91
    overall_diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    top1_constraint: C10_QAS_def_BW01_t0_f0
    top1_sensitivity: 0
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: C10_QAS_def_BW01_t0_f1
    top2_sensitivity: 0
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: C10_QAS_def_BW01_t0_f2
    top3_sensitivity: 0
    top3_binding_change: 0
    top3_dual_max_change: 0

  Period: 20250709
    objective_pred: 6.62658e+07
    objective_true: 6.62658e+07
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 32.06
    overall_diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    top1_constraint: C10_QAS_def_BW01_t0_f0
    top1_sensitivity: 0
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: C10_QAS_def_BW01_t0_f1
    top2_sensitivity: 0
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: C10_QAS_def_BW01_t0_f2
    top3_sensitivity: 0
    top3_binding_change: 0
    top3_dual_max_change: 0

  Period: 20250710
    objective_pred: 6.62643e+07
    objective_true: 6.62643e+07
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 28.16
    overall_diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    top1_constraint: C10_QAS_def_BW01_t0_f0
    top1_sensitivity: 0
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: C10_QAS_def_BW01_t0_f1
    top2_sensitivity: 0
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: C10_QAS_def_BW01_t0_f2
    top3_sensitivity: 0
    top3_binding_change: 0
    top3_dual_max_change: 0

  Period: 20250711
    objective_pred: 6.62652e+07
    objective_true: 6.62652e+07
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 23.49
    overall_diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    top1_constraint: C10_QAS_def_BW01_t0_f0
    top1_sensitivity: 0
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: C10_QAS_def_BW01_t0_f1
    top2_sensitivity: 0
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: C10_QAS_def_BW01_t0_f2
    top3_sensitivity: 0
    top3_binding_change: 0
    top3_dual_max_change: 0

  Period: 20250712
    objective_pred: 6.62644e+07
    objective_true: 6.62644e+07
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 23.58
    overall_diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    top1_constraint: C10_QAS_def_BW01_t0_f0
    top1_sensitivity: 0
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: C10_QAS_def_BW01_t0_f1
    top2_sensitivity: 0
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: C10_QAS_def_BW01_t0_f2
    top3_sensitivity: 0
    top3_binding_change: 0
    top3_dual_max_change: 0

  Period: 20250713
    objective_pred: 6.62629e+07
    objective_true: 6.62629e+07
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 32.43
    overall_diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    top1_constraint: C10_QAS_def_BW01_t0_f0
    top1_sensitivity: 0
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: C10_QAS_def_BW01_t0_f1
    top2_sensitivity: 0
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: C10_QAS_def_BW01_t0_f2
    top3_sensitivity: 0
    top3_binding_change: 0
    top3_dual_max_change: 0

  Period: 20250714
    objective_pred: 6.62642e+07
    objective_true: 6.62642e+07
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 30.77
    overall_diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    top1_constraint: C10_QAS_def_BW01_t0_f0
    top1_sensitivity: 0
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: C10_QAS_def_BW01_t0_f1
    top2_sensitivity: 0
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: C10_QAS_def_BW01_t0_f2
    top3_sensitivity: 0
    top3_binding_change: 0
    top3_dual_max_change: 0

  Period: 20250715
    objective_pred: 6.62632e+07
    objective_true: 6.62632e+07
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 28.98
    overall_diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    top1_constraint: C10_QAS_def_BW01_t0_f0
    top1_sensitivity: 0
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: C10_QAS_def_BW01_t0_f1
    top2_sensitivity: 0
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: C10_QAS_def_BW01_t0_f2
    top3_sensitivity: 0
    top3_binding_change: 0
    top3_dual_max_change: 0

  Period: 20250716
    objective_pred: 6.62643e+07
    objective_true: 6.62643e+07
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 23.41
    overall_diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    top1_constraint: C10_QAS_def_BW01_t0_f0
    top1_sensitivity: 0
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: C10_QAS_def_BW01_t0_f1
    top2_sensitivity: 0
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: C10_QAS_def_BW01_t0_f2
    top3_sensitivity: 0
    top3_binding_change: 0
    top3_dual_max_change: 0

  Period: 20250717
    objective_pred: 6.62642e+07
    objective_true: 6.62642e+07
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 34.67
    overall_diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    top1_constraint: C10_QAS_def_BW01_t0_f0
    top1_sensitivity: 0
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: C10_QAS_def_BW01_t0_f1
    top2_sensitivity: 0
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: C10_QAS_def_BW01_t0_f2
    top3_sensitivity: 0
    top3_binding_change: 0
    top3_dual_max_change: 0

  Period: 20250718
    objective_pred: 6.62633e+07
    objective_true: 6.62633e+07
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 30.4
    overall_diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    top1_constraint: C10_QAS_def_BW01_t0_f0
    top1_sensitivity: 0
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: C10_QAS_def_BW01_t0_f1
    top2_sensitivity: 0
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: C10_QAS_def_BW01_t0_f2
    top3_sensitivity: 0
    top3_binding_change: 0
    top3_dual_max_change: 0

  Period: 20250719
    objective_pred: 6.62643e+07
    objective_true: 6.62643e+07
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 32.82
    overall_diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    top1_constraint: C10_QAS_def_BW01_t0_f0
    top1_sensitivity: 0
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: C10_QAS_def_BW01_t0_f1
    top2_sensitivity: 0
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: C10_QAS_def_BW01_t0_f2
    top3_sensitivity: 0
    top3_binding_change: 0
    top3_dual_max_change: 0

  Period: 20250720
    objective_pred: 6.62641e+07
    objective_true: 6.62641e+07
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 29.09
    overall_diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    top1_constraint: C10_QAS_def_BW01_t0_f0
    top1_sensitivity: 0
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: C10_QAS_def_BW01_t0_f1
    top2_sensitivity: 0
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: C10_QAS_def_BW01_t0_f2
    top3_sensitivity: 0
    top3_binding_change: 0
    top3_dual_max_change: 0

  Period: 20250721
    objective_pred: 6.62633e+07
    objective_true: 6.62633e+07
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 23
    overall_diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    top1_constraint: C10_QAS_def_BW01_t0_f0
    top1_sensitivity: 0
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: C10_QAS_def_BW01_t0_f1
    top2_sensitivity: 0
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: C10_QAS_def_BW01_t0_f2
    top3_sensitivity: 0
    top3_binding_change: 0
    top3_dual_max_change: 0

  Period: 20250722
    objective_pred: 6.62641e+07
    objective_true: 6.62641e+07
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 21.58
    overall_diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    top1_constraint: C10_QAS_def_BW01_t0_f0
    top1_sensitivity: 0
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: C10_QAS_def_BW01_t0_f1
    top2_sensitivity: 0
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: C10_QAS_def_BW01_t0_f2
    top3_sensitivity: 0
    top3_binding_change: 0
    top3_dual_max_change: 0

  Period: 20250723
    objective_pred: 6.62637e+07
    objective_true: 6.62637e+07
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 22.95
    overall_diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    top1_constraint: C10_QAS_def_BW01_t0_f0
    top1_sensitivity: 0
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: C10_QAS_def_BW01_t0_f1
    top2_sensitivity: 0
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: C10_QAS_def_BW01_t0_f2
    top3_sensitivity: 0
    top3_binding_change: 0
    top3_dual_max_change: 0

  Period: 20250724
    objective_pred: 6.62639e+07
    objective_true: 6.62639e+07
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 25.9
    overall_diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    top1_constraint: C10_QAS_def_BW01_t0_f0
    top1_sensitivity: 0
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: C10_QAS_def_BW01_t0_f1
    top2_sensitivity: 0
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: C10_QAS_def_BW01_t0_f2
    top3_sensitivity: 0
    top3_binding_change: 0
    top3_dual_max_change: 0

  Period: 20250725
    objective_pred: 6.62639e+07
    objective_true: 6.62639e+07
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 29.34
    overall_diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    top1_constraint: C10_QAS_def_BW01_t0_f0
    top1_sensitivity: 0
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: C10_QAS_def_BW01_t0_f1
    top2_sensitivity: 0
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: C10_QAS_def_BW01_t0_f2
    top3_sensitivity: 0
    top3_binding_change: 0
    top3_dual_max_change: 0

  Period: 20250726
    objective_pred: 6.62644e+07
    objective_true: 6.62644e+07
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 18.92
    overall_diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    top1_constraint: C10_QAS_def_BW01_t0_f0
    top1_sensitivity: 0
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: C10_QAS_def_BW01_t0_f1
    top2_sensitivity: 0
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: C10_QAS_def_BW01_t0_f2
    top3_sensitivity: 0
    top3_binding_change: 0
    top3_dual_max_change: 0

  Period: 20250727
    objective_pred: 6.6264e+07
    objective_true: 6.6264e+07
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 20.36
    overall_diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    top1_constraint: C10_QAS_def_BW01_t0_f0
    top1_sensitivity: 0
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: C10_QAS_def_BW01_t0_f1
    top2_sensitivity: 0
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: C10_QAS_def_BW01_t0_f2
    top3_sensitivity: 0
    top3_binding_change: 0
    top3_dual_max_change: 0

  Period: 20250728
    objective_pred: 6.62646e+07
    objective_true: 6.62646e+07
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 27.2
    overall_diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    top1_constraint: C10_QAS_def_BW01_t0_f0
    top1_sensitivity: 0
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: C10_QAS_def_BW01_t0_f1
    top2_sensitivity: 0
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: C10_QAS_def_BW01_t0_f2
    top3_sensitivity: 0
    top3_binding_change: 0
    top3_dual_max_change: 0

  Period: 20250729
    objective_pred: 6.62652e+07
    objective_true: 6.62652e+07
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 50.82
    overall_diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    top1_constraint: C10_QAS_def_BW01_t0_f0
    top1_sensitivity: 0
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: C10_QAS_def_BW01_t0_f1
    top2_sensitivity: 0
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: C10_QAS_def_BW01_t0_f2
    top3_sensitivity: 0
    top3_binding_change: 0
    top3_dual_max_change: 0

  Period: 20250730
    objective_pred: 6.62662e+07
    objective_true: 6.62662e+07
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 28.76
    overall_diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    top1_constraint: C10_QAS_def_BW01_t0_f0
    top1_sensitivity: 0
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: C10_QAS_def_BW01_t0_f1
    top2_sensitivity: 0
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: C10_QAS_def_BW01_t0_f2
    top3_sensitivity: 0
    top3_binding_change: 0
    top3_dual_max_change: 0

  Period: 20250731
    objective_pred: 6.62649e+07
    objective_true: 6.62649e+07
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 39.22
    overall_diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    top1_constraint: C10_QAS_def_BW01_t0_f0
    top1_sensitivity: 0
    top1_binding_change: 0
    top1_dual_max_change: 0
    top2_constraint: C10_QAS_def_BW01_t0_f1
    top2_sensitivity: 0
    top2_binding_change: 0
    top2_dual_max_change: 0
    top3_constraint: C10_QAS_def_BW01_t0_f2
    top3_sensitivity: 0
    top3_binding_change: 0
    top3_dual_max_change: 0

[Detailed Attribution Reports for Top 6 Objective-Impact Periods]

------------------------------------------------------------
Detailed Attribution Report for Period 20250701 (|objective_diff|=0.00)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 66,266,105.85
  Actual scenario: 66,266,105.85
  Difference: +0.00 (+0.0%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C10_QAS_def_BW01_t0_f0
      Sensitivity score: 0.000 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +0 intervals
      Diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C10_QAS_def_BW01_t0_f1
      Sensitivity score: 0.000 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +0 intervals
      Diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C10_QAS_def_BW01_t0_f2
      Sensitivity score: 0.000 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +0 intervals
      Diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C10_QAS_def_BW01_t0_f3
      Sensitivity score: 0.000 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +0 intervals
      Diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C10_QAS_def_BW01_t0_f4
      Sensitivity score: 0.000 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +0 intervals
      Diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

[Decision Change Attribution]

  p_AS:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  u:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  v:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  w:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  s_en_lb:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  s_en_ub:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  r_up_slack:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  r_dn_slack:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 0 of 0 suggestions

[Overall Diagnosis]
  The strategy model is robust to forecast error, and the objective is almost unaffected

------------------------------------------------------------
Detailed Attribution Report for Period 20250702 (|objective_diff|=0.00)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 66,267,595.85
  Actual scenario: 66,267,595.85
  Difference: +0.00 (+0.0%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C10_QAS_def_BW01_t0_f0
      Sensitivity score: 0.000 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +0 intervals
      Diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C10_QAS_def_BW01_t0_f1
      Sensitivity score: 0.000 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +0 intervals
      Diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C10_QAS_def_BW01_t0_f2
      Sensitivity score: 0.000 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +0 intervals
      Diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C10_QAS_def_BW01_t0_f3
      Sensitivity score: 0.000 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +0 intervals
      Diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C10_QAS_def_BW01_t0_f4
      Sensitivity score: 0.000 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +0 intervals
      Diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

[Decision Change Attribution]

  p_AS:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  u:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  v:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  w:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  s_en_lb:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  s_en_ub:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  r_up_slack:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  r_dn_slack:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 0 of 0 suggestions

[Overall Diagnosis]
  The strategy model is robust to forecast error, and the objective is almost unaffected

------------------------------------------------------------
Detailed Attribution Report for Period 20250703 (|objective_diff|=0.00)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 66,267,477.65
  Actual scenario: 66,267,477.65
  Difference: +0.00 (+0.0%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C10_QAS_def_BW01_t0_f0
      Sensitivity score: 0.000 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +0 intervals
      Diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C10_QAS_def_BW01_t0_f1
      Sensitivity score: 0.000 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +0 intervals
      Diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C10_QAS_def_BW01_t0_f2
      Sensitivity score: 0.000 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +0 intervals
      Diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C10_QAS_def_BW01_t0_f3
      Sensitivity score: 0.000 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +0 intervals
      Diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C10_QAS_def_BW01_t0_f4
      Sensitivity score: 0.000 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +0 intervals
      Diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

[Decision Change Attribution]

  p_AS:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  u:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  v:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  w:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  s_en_lb:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  s_en_ub:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  r_up_slack:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  r_dn_slack:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 0 of 0 suggestions

[Overall Diagnosis]
  The strategy model is robust to forecast error, and the objective is almost unaffected

------------------------------------------------------------
Detailed Attribution Report for Period 20250704 (|objective_diff|=0.00)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 66,264,008.75
  Actual scenario: 66,264,008.75
  Difference: +0.00 (+0.0%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C10_QAS_def_BW01_t0_f0
      Sensitivity score: 0.000 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +0 intervals
      Diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C10_QAS_def_BW01_t0_f1
      Sensitivity score: 0.000 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +0 intervals
      Diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C10_QAS_def_BW01_t0_f2
      Sensitivity score: 0.000 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +0 intervals
      Diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C10_QAS_def_BW01_t0_f3
      Sensitivity score: 0.000 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +0 intervals
      Diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C10_QAS_def_BW01_t0_f4
      Sensitivity score: 0.000 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +0 intervals
      Diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

[Decision Change Attribution]

  p_AS:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  u:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  v:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  w:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  s_en_lb:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  s_en_ub:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  r_up_slack:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  r_dn_slack:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 0 of 0 suggestions

[Overall Diagnosis]
  The strategy model is robust to forecast error, and the objective is almost unaffected

------------------------------------------------------------
Detailed Attribution Report for Period 20250705 (|objective_diff|=0.00)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 66,263,591.78
  Actual scenario: 66,263,591.78
  Difference: +0.00 (+0.0%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C10_QAS_def_BW01_t0_f0
      Sensitivity score: 0.000 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +0 intervals
      Diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C10_QAS_def_BW01_t0_f1
      Sensitivity score: 0.000 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +0 intervals
      Diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C10_QAS_def_BW01_t0_f2
      Sensitivity score: 0.000 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +0 intervals
      Diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C10_QAS_def_BW01_t0_f3
      Sensitivity score: 0.000 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +0 intervals
      Diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C10_QAS_def_BW01_t0_f4
      Sensitivity score: 0.000 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +0 intervals
      Diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

[Decision Change Attribution]

  p_AS:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  u:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  v:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  w:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  s_en_lb:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  s_en_ub:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  r_up_slack:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  r_dn_slack:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 0 of 0 suggestions

[Overall Diagnosis]
  The strategy model is robust to forecast error, and the objective is almost unaffected

------------------------------------------------------------
Detailed Attribution Report for Period 20250706 (|objective_diff|=0.00)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 66,264,562.15
  Actual scenario: 66,264,562.15
  Difference: +0.00 (+0.0%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C10_QAS_def_BW01_t0_f0
      Sensitivity score: 0.000 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +0 intervals
      Diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C10_QAS_def_BW01_t0_f1
      Sensitivity score: 0.000 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +0 intervals
      Diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C10_QAS_def_BW01_t0_f2
      Sensitivity score: 0.000 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +0 intervals
      Diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C10_QAS_def_BW01_t0_f3
      Sensitivity score: 0.000 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +0 intervals
      Diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C10_QAS_def_BW01_t0_f4
      Sensitivity score: 0.000 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +0 intervals
      Diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

[Decision Change Attribution]

  p_AS:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  u:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  v:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  w:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  s_en_lb:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  s_en_ub:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  r_up_slack:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  r_dn_slack:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 0 of 0 suggestions

[Overall Diagnosis]
  The strategy model is robust to forecast error, and the objective is almost unaffected

[Top 150 Constraint Attribution Report Across Remaining Periods]
  Aggregated from 25 remaining periods; showing top 150 of 14184 constraints by average sensitivity.

  [1] C10_QAS_def_BW01_t0_f0
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [2] C10_QAS_def_BW01_t0_f1
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [3] C10_QAS_def_BW01_t0_f2
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [4] C10_QAS_def_BW01_t0_f3
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [5] C10_QAS_def_BW01_t0_f4
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [6] C10_QAS_def_BW01_t0_f5
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [7] C10_QAS_def_BW01_t0_f6
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [8] C10_QAS_def_BW01_t0_f7
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [9] C10_QAS_def_BW01_t0_f8
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [10] C10_QAS_def_BW01_t0_f9
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [11] C10_QAS_def_BW01_t10_f0
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [12] C10_QAS_def_BW01_t10_f1
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [13] C10_QAS_def_BW01_t10_f2
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [14] C10_QAS_def_BW01_t10_f3
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [15] C10_QAS_def_BW01_t10_f4
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [16] C10_QAS_def_BW01_t10_f5
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [17] C10_QAS_def_BW01_t10_f6
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [18] C10_QAS_def_BW01_t10_f7
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [19] C10_QAS_def_BW01_t10_f8
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [20] C10_QAS_def_BW01_t10_f9
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [21] C10_QAS_def_BW01_t11_f0
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [22] C10_QAS_def_BW01_t11_f1
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [23] C10_QAS_def_BW01_t11_f2
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [24] C10_QAS_def_BW01_t11_f3
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [25] C10_QAS_def_BW01_t11_f4
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [26] C10_QAS_def_BW01_t11_f5
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [27] C10_QAS_def_BW01_t11_f6
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [28] C10_QAS_def_BW01_t11_f7
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [29] C10_QAS_def_BW01_t11_f8
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [30] C10_QAS_def_BW01_t11_f9
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [31] C10_QAS_def_BW01_t12_f0
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [32] C10_QAS_def_BW01_t12_f1
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [33] C10_QAS_def_BW01_t12_f2
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [34] C10_QAS_def_BW01_t12_f3
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [35] C10_QAS_def_BW01_t12_f4
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [36] C10_QAS_def_BW01_t12_f5
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [37] C10_QAS_def_BW01_t12_f6
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [38] C10_QAS_def_BW01_t12_f7
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [39] C10_QAS_def_BW01_t12_f8
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [40] C10_QAS_def_BW01_t12_f9
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [41] C10_QAS_def_BW01_t13_f0
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [42] C10_QAS_def_BW01_t13_f1
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [43] C10_QAS_def_BW01_t13_f2
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [44] C10_QAS_def_BW01_t13_f3
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [45] C10_QAS_def_BW01_t13_f4
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [46] C10_QAS_def_BW01_t13_f5
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [47] C10_QAS_def_BW01_t13_f6
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [48] C10_QAS_def_BW01_t13_f7
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [49] C10_QAS_def_BW01_t13_f8
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [50] C10_QAS_def_BW01_t13_f9
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [51] C10_QAS_def_BW01_t14_f0
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [52] C10_QAS_def_BW01_t14_f1
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [53] C10_QAS_def_BW01_t14_f2
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [54] C10_QAS_def_BW01_t14_f3
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [55] C10_QAS_def_BW01_t14_f4
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [56] C10_QAS_def_BW01_t14_f5
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [57] C10_QAS_def_BW01_t14_f6
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [58] C10_QAS_def_BW01_t14_f7
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [59] C10_QAS_def_BW01_t14_f8
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [60] C10_QAS_def_BW01_t14_f9
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [61] C10_QAS_def_BW01_t15_f0
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [62] C10_QAS_def_BW01_t15_f1
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [63] C10_QAS_def_BW01_t15_f2
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [64] C10_QAS_def_BW01_t15_f3
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [65] C10_QAS_def_BW01_t15_f4
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [66] C10_QAS_def_BW01_t15_f5
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [67] C10_QAS_def_BW01_t15_f6
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [68] C10_QAS_def_BW01_t15_f7
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [69] C10_QAS_def_BW01_t15_f8
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [70] C10_QAS_def_BW01_t15_f9
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [71] C10_QAS_def_BW01_t16_f0
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [72] C10_QAS_def_BW01_t16_f1
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [73] C10_QAS_def_BW01_t16_f2
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [74] C10_QAS_def_BW01_t16_f3
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [75] C10_QAS_def_BW01_t16_f4
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [76] C10_QAS_def_BW01_t16_f5
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [77] C10_QAS_def_BW01_t16_f6
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [78] C10_QAS_def_BW01_t16_f7
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [79] C10_QAS_def_BW01_t16_f8
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [80] C10_QAS_def_BW01_t16_f9
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [81] C10_QAS_def_BW01_t17_f0
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [82] C10_QAS_def_BW01_t17_f1
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [83] C10_QAS_def_BW01_t17_f2
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [84] C10_QAS_def_BW01_t17_f3
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [85] C10_QAS_def_BW01_t17_f4
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [86] C10_QAS_def_BW01_t17_f5
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [87] C10_QAS_def_BW01_t17_f6
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [88] C10_QAS_def_BW01_t17_f7
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [89] C10_QAS_def_BW01_t17_f8
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [90] C10_QAS_def_BW01_t17_f9
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [91] C10_QAS_def_BW01_t18_f0
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [92] C10_QAS_def_BW01_t18_f1
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [93] C10_QAS_def_BW01_t18_f2
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [94] C10_QAS_def_BW01_t18_f3
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [95] C10_QAS_def_BW01_t18_f4
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [96] C10_QAS_def_BW01_t18_f5
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [97] C10_QAS_def_BW01_t18_f6
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [98] C10_QAS_def_BW01_t18_f7
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [99] C10_QAS_def_BW01_t18_f8
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [100] C10_QAS_def_BW01_t18_f9
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [101] C10_QAS_def_BW01_t19_f0
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [102] C10_QAS_def_BW01_t19_f1
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [103] C10_QAS_def_BW01_t19_f2
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [104] C10_QAS_def_BW01_t19_f3
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [105] C10_QAS_def_BW01_t19_f4
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [106] C10_QAS_def_BW01_t19_f5
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [107] C10_QAS_def_BW01_t19_f6
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [108] C10_QAS_def_BW01_t19_f7
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [109] C10_QAS_def_BW01_t19_f8
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [110] C10_QAS_def_BW01_t19_f9
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [111] C10_QAS_def_BW01_t1_f0
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [112] C10_QAS_def_BW01_t1_f1
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [113] C10_QAS_def_BW01_t1_f2
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [114] C10_QAS_def_BW01_t1_f3
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [115] C10_QAS_def_BW01_t1_f4
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [116] C10_QAS_def_BW01_t1_f5
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [117] C10_QAS_def_BW01_t1_f6
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [118] C10_QAS_def_BW01_t1_f7
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [119] C10_QAS_def_BW01_t1_f8
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [120] C10_QAS_def_BW01_t1_f9
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [121] C10_QAS_def_BW01_t20_f0
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [122] C10_QAS_def_BW01_t20_f1
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [123] C10_QAS_def_BW01_t20_f2
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [124] C10_QAS_def_BW01_t20_f3
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [125] C10_QAS_def_BW01_t20_f4
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [126] C10_QAS_def_BW01_t20_f5
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [127] C10_QAS_def_BW01_t20_f6
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [128] C10_QAS_def_BW01_t20_f7
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [129] C10_QAS_def_BW01_t20_f8
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [130] C10_QAS_def_BW01_t20_f9
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [131] C10_QAS_def_BW01_t21_f0
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [132] C10_QAS_def_BW01_t21_f1
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [133] C10_QAS_def_BW01_t21_f2
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [134] C10_QAS_def_BW01_t21_f3
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [135] C10_QAS_def_BW01_t21_f4
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [136] C10_QAS_def_BW01_t21_f5
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [137] C10_QAS_def_BW01_t21_f6
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [138] C10_QAS_def_BW01_t21_f7
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [139] C10_QAS_def_BW01_t21_f8
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [140] C10_QAS_def_BW01_t21_f9
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [141] C10_QAS_def_BW01_t22_f0
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [142] C10_QAS_def_BW01_t22_f1
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [143] C10_QAS_def_BW01_t22_f2
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [144] C10_QAS_def_BW01_t22_f3
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [145] C10_QAS_def_BW01_t22_f4
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [146] C10_QAS_def_BW01_t22_f5
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [147] C10_QAS_def_BW01_t22_f6
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [148] C10_QAS_def_BW01_t22_f7
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [149] C10_QAS_def_BW01_t22_f8
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

  [150] C10_QAS_def_BW01_t22_f9
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250707', '20250708', '20250709', '20250710', '20250711']

============================================================
