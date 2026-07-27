
============================================================
Batch Attribution Analysis Report
============================================================

[Per-Period Objective Summary] (30 periods)
  20250401: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250402: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250403: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250404: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250405: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250406: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250407: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250408: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250409: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250410: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250411: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250412: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250413: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250414: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250415: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250416: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250417: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250418: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250419: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250420: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250421: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250422: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250423: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250424: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250425: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250426: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250427: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250428: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250429: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat
  20250430: objective_diff=+0.00, top_constraint=C10_QAS_def_BW01_t0_f0, worst_forecast=P_E_hat

[Optimization Model Attribution Across Periods]

============================================================
Batch Attribution Summary
============================================================

[High-Frequency Sensitive Constraints Across Periods] (30 periods)

[Objective Difference Statistics]
  Mean: +0.00
  Standard deviation: 0.00
  Max: +0.00
  Min: +0.00

[Batch Forecast Bias Summary]
  P_E_hat: avg_MAE=264.15, avg_RMSE=943.67, avg_MBE=+116.23, normal_ratio=0.00, heavy_tail_ratio=1.00, worst_grade=INVALID

[Pooled Forecast-vs-Actual Statistical Analysis Across All Periods]

[Forecast Error Statistics]
  P_E_hat: MAE=264.15, bias=+116.23, MAPE=177.8%

[Forecast-vs-Actual Bias Statistical Analysis]
  Features analyzed: 1
  Worst feature by RMSE: P_E_hat (RMSE=1146.08)
  Non-normal features: ['P_E_hat']
  Heavy-tail features: ['P_E_hat']
  Unreliable features: ['P_E_hat']
  Showing top 1 of 1 feature bias reports

  [Feature] P_E_hat
    Accuracy: MAE=264.15, RMSE=1146.08, MAPE=177.76%, MBE=+116.23, R2=-25.774
    Distribution: std=1140.17, skew=+4.82, kurtosis=+43.73, Shapiro-Wilk检验 p=0.0000, normal=False
    Quantiles: P5=-48.90, P50=13.89, P95=254.60, heavy_tail=True (extreme_ratio=3.75%)
    Temporal: serial_corr=True, trend=改善 (-57.69)
    Conditional: high_vol_mape=0.00%, calm_mape=177.76%, direction_acc=84.93%
    Usability: INVALID | The forecast is invalid and the arbitrage logic cannot be trusted. | Recommended action: Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.

[Batch Summary Rows]

  Period: 20250401
    objective_pred: -660287
    objective_true: -660287
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 239.73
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

  Period: 20250402
    objective_pred: -656550
    objective_true: -656550
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 246.67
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

  Period: 20250403
    objective_pred: -662254
    objective_true: -662254
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 364.48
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

  Period: 20250404
    objective_pred: -660293
    objective_true: -660293
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 169.88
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

  Period: 20250405
    objective_pred: -655148
    objective_true: -655148
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 102.4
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

  Period: 20250406
    objective_pred: -655251
    objective_true: -655251
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 310.96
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

  Period: 20250407
    objective_pred: -657925
    objective_true: -657925
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 452.31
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

  Period: 20250408
    objective_pred: -645779
    objective_true: -645779
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 435.42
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

  Period: 20250409
    objective_pred: -643299
    objective_true: -643299
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 484.03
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

  Period: 20250410
    objective_pred: -647993
    objective_true: -647993
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 531.16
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

  Period: 20250411
    objective_pred: -661100
    objective_true: -661100
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 676.15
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

  Period: 20250412
    objective_pred: -659333
    objective_true: -659333
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 149.9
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

  Period: 20250413
    objective_pred: -658416
    objective_true: -658416
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 138.44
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

  Period: 20250414
    objective_pred: -659903
    objective_true: -659903
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 679.28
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

  Period: 20250415
    objective_pred: -661413
    objective_true: -661413
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 204.39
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

  Period: 20250416
    objective_pred: -660946
    objective_true: -660946
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 532.58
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

  Period: 20250417
    objective_pred: -662171
    objective_true: -662171
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 318.66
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

  Period: 20250418
    objective_pred: -662016
    objective_true: -662016
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 128.8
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

  Period: 20250419
    objective_pred: -667939
    objective_true: -667939
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 74.26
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

  Period: 20250420
    objective_pred: -669549
    objective_true: -669549
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 184.17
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

  Period: 20250421
    objective_pred: -671840
    objective_true: -671840
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 137.04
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

  Period: 20250422
    objective_pred: -672649
    objective_true: -672649
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 224.69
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

  Period: 20250423
    objective_pred: -671668
    objective_true: -671668
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 108.12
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

  Period: 20250424
    objective_pred: -670184
    objective_true: -670184
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 172.96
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

  Period: 20250425
    objective_pred: -670442
    objective_true: -670442
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 79.24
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

  Period: 20250426
    objective_pred: -671400
    objective_true: -671400
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 66.09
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

  Period: 20250427
    objective_pred: -671905
    objective_true: -671905
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 90.58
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

  Period: 20250428
    objective_pred: -667539
    objective_true: -667539
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 297.29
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

  Period: 20250429
    objective_pred: -669553
    objective_true: -669553
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 164.01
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

  Period: 20250430
    objective_pred: -667898
    objective_true: -667898
    objective_diff: 0
    objective_diff_pct: 0
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C10_QAS_def_BW01_t0_f0
    top_sensitivity_score: 0
    total_binding_change: 0
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 160.69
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
Detailed Attribution Report for Period 20250401 (|objective_diff|=0.00)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: -660,287.20
  Actual scenario: -660,287.20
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
Detailed Attribution Report for Period 20250402 (|objective_diff|=0.00)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: -656,550.12
  Actual scenario: -656,550.12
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
Detailed Attribution Report for Period 20250403 (|objective_diff|=0.00)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: -662,253.62
  Actual scenario: -662,253.62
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
Detailed Attribution Report for Period 20250404 (|objective_diff|=0.00)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: -660,293.30
  Actual scenario: -660,293.30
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
Detailed Attribution Report for Period 20250405 (|objective_diff|=0.00)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: -655,147.76
  Actual scenario: -655,147.76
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
Detailed Attribution Report for Period 20250406 (|objective_diff|=0.00)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: -655,250.66
  Actual scenario: -655,250.66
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
  Aggregated from 24 remaining periods; showing top 150 of 14184 constraints by average sensitivity.

  [1] C10_QAS_def_BW01_t0_f0
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [2] C10_QAS_def_BW01_t0_f1
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [3] C10_QAS_def_BW01_t0_f2
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [4] C10_QAS_def_BW01_t0_f3
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [5] C10_QAS_def_BW01_t0_f4
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [6] C10_QAS_def_BW01_t0_f5
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [7] C10_QAS_def_BW01_t0_f6
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [8] C10_QAS_def_BW01_t0_f7
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [9] C10_QAS_def_BW01_t0_f8
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [10] C10_QAS_def_BW01_t0_f9
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [11] C10_QAS_def_BW01_t10_f0
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [12] C10_QAS_def_BW01_t10_f1
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [13] C10_QAS_def_BW01_t10_f2
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [14] C10_QAS_def_BW01_t10_f3
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [15] C10_QAS_def_BW01_t10_f4
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [16] C10_QAS_def_BW01_t10_f5
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [17] C10_QAS_def_BW01_t10_f6
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [18] C10_QAS_def_BW01_t10_f7
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [19] C10_QAS_def_BW01_t10_f8
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [20] C10_QAS_def_BW01_t10_f9
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [21] C10_QAS_def_BW01_t11_f0
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [22] C10_QAS_def_BW01_t11_f1
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [23] C10_QAS_def_BW01_t11_f2
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [24] C10_QAS_def_BW01_t11_f3
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [25] C10_QAS_def_BW01_t11_f4
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [26] C10_QAS_def_BW01_t11_f5
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [27] C10_QAS_def_BW01_t11_f6
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [28] C10_QAS_def_BW01_t11_f7
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [29] C10_QAS_def_BW01_t11_f8
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [30] C10_QAS_def_BW01_t11_f9
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [31] C10_QAS_def_BW01_t12_f0
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [32] C10_QAS_def_BW01_t12_f1
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [33] C10_QAS_def_BW01_t12_f2
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [34] C10_QAS_def_BW01_t12_f3
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [35] C10_QAS_def_BW01_t12_f4
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [36] C10_QAS_def_BW01_t12_f5
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [37] C10_QAS_def_BW01_t12_f6
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [38] C10_QAS_def_BW01_t12_f7
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [39] C10_QAS_def_BW01_t12_f8
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [40] C10_QAS_def_BW01_t12_f9
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [41] C10_QAS_def_BW01_t13_f0
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [42] C10_QAS_def_BW01_t13_f1
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [43] C10_QAS_def_BW01_t13_f2
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [44] C10_QAS_def_BW01_t13_f3
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [45] C10_QAS_def_BW01_t13_f4
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [46] C10_QAS_def_BW01_t13_f5
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [47] C10_QAS_def_BW01_t13_f6
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [48] C10_QAS_def_BW01_t13_f7
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [49] C10_QAS_def_BW01_t13_f8
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [50] C10_QAS_def_BW01_t13_f9
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [51] C10_QAS_def_BW01_t14_f0
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [52] C10_QAS_def_BW01_t14_f1
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [53] C10_QAS_def_BW01_t14_f2
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [54] C10_QAS_def_BW01_t14_f3
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [55] C10_QAS_def_BW01_t14_f4
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [56] C10_QAS_def_BW01_t14_f5
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [57] C10_QAS_def_BW01_t14_f6
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [58] C10_QAS_def_BW01_t14_f7
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [59] C10_QAS_def_BW01_t14_f8
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [60] C10_QAS_def_BW01_t14_f9
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [61] C10_QAS_def_BW01_t15_f0
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [62] C10_QAS_def_BW01_t15_f1
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [63] C10_QAS_def_BW01_t15_f2
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [64] C10_QAS_def_BW01_t15_f3
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [65] C10_QAS_def_BW01_t15_f4
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [66] C10_QAS_def_BW01_t15_f5
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [67] C10_QAS_def_BW01_t15_f6
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [68] C10_QAS_def_BW01_t15_f7
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [69] C10_QAS_def_BW01_t15_f8
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [70] C10_QAS_def_BW01_t15_f9
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [71] C10_QAS_def_BW01_t16_f0
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [72] C10_QAS_def_BW01_t16_f1
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [73] C10_QAS_def_BW01_t16_f2
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [74] C10_QAS_def_BW01_t16_f3
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [75] C10_QAS_def_BW01_t16_f4
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [76] C10_QAS_def_BW01_t16_f5
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [77] C10_QAS_def_BW01_t16_f6
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [78] C10_QAS_def_BW01_t16_f7
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [79] C10_QAS_def_BW01_t16_f8
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [80] C10_QAS_def_BW01_t16_f9
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [81] C10_QAS_def_BW01_t17_f0
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [82] C10_QAS_def_BW01_t17_f1
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [83] C10_QAS_def_BW01_t17_f2
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [84] C10_QAS_def_BW01_t17_f3
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [85] C10_QAS_def_BW01_t17_f4
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [86] C10_QAS_def_BW01_t17_f5
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [87] C10_QAS_def_BW01_t17_f6
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [88] C10_QAS_def_BW01_t17_f7
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [89] C10_QAS_def_BW01_t17_f8
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [90] C10_QAS_def_BW01_t17_f9
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [91] C10_QAS_def_BW01_t18_f0
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [92] C10_QAS_def_BW01_t18_f1
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [93] C10_QAS_def_BW01_t18_f2
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [94] C10_QAS_def_BW01_t18_f3
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [95] C10_QAS_def_BW01_t18_f4
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [96] C10_QAS_def_BW01_t18_f5
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [97] C10_QAS_def_BW01_t18_f6
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [98] C10_QAS_def_BW01_t18_f7
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [99] C10_QAS_def_BW01_t18_f8
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [100] C10_QAS_def_BW01_t18_f9
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [101] C10_QAS_def_BW01_t19_f0
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [102] C10_QAS_def_BW01_t19_f1
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [103] C10_QAS_def_BW01_t19_f2
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [104] C10_QAS_def_BW01_t19_f3
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [105] C10_QAS_def_BW01_t19_f4
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [106] C10_QAS_def_BW01_t19_f5
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [107] C10_QAS_def_BW01_t19_f6
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [108] C10_QAS_def_BW01_t19_f7
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [109] C10_QAS_def_BW01_t19_f8
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [110] C10_QAS_def_BW01_t19_f9
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [111] C10_QAS_def_BW01_t1_f0
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [112] C10_QAS_def_BW01_t1_f1
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [113] C10_QAS_def_BW01_t1_f2
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [114] C10_QAS_def_BW01_t1_f3
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [115] C10_QAS_def_BW01_t1_f4
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [116] C10_QAS_def_BW01_t1_f5
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [117] C10_QAS_def_BW01_t1_f6
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [118] C10_QAS_def_BW01_t1_f7
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [119] C10_QAS_def_BW01_t1_f8
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [120] C10_QAS_def_BW01_t1_f9
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [121] C10_QAS_def_BW01_t20_f0
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [122] C10_QAS_def_BW01_t20_f1
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [123] C10_QAS_def_BW01_t20_f2
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [124] C10_QAS_def_BW01_t20_f3
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [125] C10_QAS_def_BW01_t20_f4
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [126] C10_QAS_def_BW01_t20_f5
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [127] C10_QAS_def_BW01_t20_f6
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [128] C10_QAS_def_BW01_t20_f7
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [129] C10_QAS_def_BW01_t20_f8
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [130] C10_QAS_def_BW01_t20_f9
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [131] C10_QAS_def_BW01_t21_f0
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [132] C10_QAS_def_BW01_t21_f1
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [133] C10_QAS_def_BW01_t21_f2
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [134] C10_QAS_def_BW01_t21_f3
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [135] C10_QAS_def_BW01_t21_f4
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [136] C10_QAS_def_BW01_t21_f5
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [137] C10_QAS_def_BW01_t21_f6
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [138] C10_QAS_def_BW01_t21_f7
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [139] C10_QAS_def_BW01_t21_f8
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [140] C10_QAS_def_BW01_t21_f9
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [141] C10_QAS_def_BW01_t22_f0
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [142] C10_QAS_def_BW01_t22_f1
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [143] C10_QAS_def_BW01_t22_f2
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [144] C10_QAS_def_BW01_t22_f3
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [145] C10_QAS_def_BW01_t22_f4
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [146] C10_QAS_def_BW01_t22_f5
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [147] C10_QAS_def_BW01_t22_f6
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [148] C10_QAS_def_BW01_t22_f7
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [149] C10_QAS_def_BW01_t22_f8
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

  [150] C10_QAS_def_BW01_t22_f9
    Average sensitivity: 0.000 | Max sensitivity: 0.000 | Dominant priority: HIGH
    Covered periods: 24 | Average |objective_diff|: 0.00
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=0.000, slack_mean_ratio=0.000
    Priority counts: HIGH=0, MEDIUM=0, LOW=24
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250407', '20250408', '20250409', '20250410', '20250411']

============================================================
