
============================================================
Batch Attribution Analysis Report
============================================================

[Per-Period Objective Summary] (1 periods)
  20260101: objective_diff=+0.00, top_constraint=C3a_load_accept_BW01_t15_p0, worst_forecast=P_E_hat

[Optimization Model Attribution Across Periods]

============================================================
Batch Attribution Summary
============================================================

[High-Frequency Sensitive Constraints Across Periods] (1 periods)

[Objective Difference Statistics]
  Mean: +0.00
  Standard deviation: nan
  Max: +0.00
  Min: +0.00

[Batch Forecast Bias Summary]
  P_E_hat: avg_MAE=11.34, avg_RMSE=16.56, avg_MBE=-3.99, normal_ratio=0.00, heavy_tail_ratio=1.00, worst_grade=INVALID

[Per-Period Detailed Attribution Reports]

------------------------------------------------------------
Detailed Attribution Report for Period 20260101
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: -0.00
  Actual scenario: -0.00
  Difference: +0.00 (+0.0%)

[Forecast Error Statistics]
  P_E_hat: MAE=11.34, bias=-3.99, MAPE=28158197.1%

[Forecast-vs-Actual Bias Statistical Analysis]
  Features analyzed: 1
  Worst feature by RMSE: P_E_hat (RMSE=16.56)
  Non-normal features: ['P_E_hat']
  Heavy-tail features: ['P_E_hat']
  Unreliable features: ['P_E_hat']
  Showing top 1 of 1 feature bias reports

  [Feature] P_E_hat
    Accuracy: MAE=11.34, RMSE=16.56, MAPE=3337.28%, MBE=-3.99, R2=0.627
    Distribution: std=16.07, skew=-1.39, kurtosis=+5.39, Shapiro-Wilk检验 p=0.0004, normal=False
    Quantiles: P5=-25.09, P50=-1.92, P95=20.98, heavy_tail=True (extreme_ratio=2.08%)
    Temporal: serial_corr=True, trend=改善 (-563098586240.31)
    Conditional: high_vol_mape=0.00%, calm_mape=281549299365.19%, direction_acc=91.67%
    Usability: INVALID | The forecast is invalid and the arbitrage logic cannot be trusted. | Recommended action: Switch immediately to a rule-based strategy and remove the arbitrage term from the objective.

[Constraint Sensitivity Ranking (Top 5)]

  [1] C3a_load_accept_BW01_t15_p0
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C3a_load_accept_BW01_t15_p1
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C3a_load_accept_BW01_t15_p2
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C3a_load_accept_BW01_t16_p0
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C3a_load_accept_BW01_t16_p1
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

[Decision Change Attribution]

  p_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  p_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  p_AS:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  delta_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  delta_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_load:
    Maximum change: 1.00, mean change: 0.14
    Dominant constraint: unknown (contribution 0.0%)

  accept_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_as:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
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

  Q_load_t:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_off_t:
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

[Improvement Suggestions]
  Showing top 668 of 668 suggestions

  🟢 [LOW] C3a_load_accept_BW01_t15_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t15_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t15_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t15_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t15_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t15_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t16_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t16_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t16_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t16_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t16_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t16_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t17_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t17_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t17_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t17_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t17_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t17_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t20_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t20_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t20_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t20_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t20_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t20_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t23_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t23_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t23_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t23_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t23_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t23_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t24_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t24_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t24_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t24_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t24_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t24_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t25_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t25_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t25_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t25_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t25_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t25_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t26_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t26_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t26_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t26_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t26_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t26_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t27_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t27_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t27_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t27_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t27_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t27_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t28_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t28_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t28_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t28_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t28_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t28_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t30_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t30_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t30_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t30_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t30_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t30_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t31_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t31_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t31_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t31_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t31_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t31_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t36_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t36_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t36_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t36_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t36_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t36_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t36_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t36_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t36_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t36_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t36_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t36_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t36_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t36_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t37_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t37_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t37_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t37_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t37_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t37_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t37_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t37_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t37_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t37_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t37_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t37_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t37_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t37_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t38_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t38_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t38_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t38_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t38_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t38_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t38_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t38_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t38_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t38_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t38_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t38_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t38_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t38_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t38_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t38_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t38_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t38_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW01_t38_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW01_t38_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t15_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t15_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t15_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t15_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t15_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t15_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t16_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t16_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t16_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t16_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t16_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t16_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t17_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t17_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t17_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t17_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t17_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t17_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t20_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t20_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t20_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t20_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t20_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t20_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t23_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t23_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t23_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t23_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t23_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t23_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t24_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t24_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t24_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t24_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t24_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t24_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t25_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t25_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t25_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t25_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t25_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t25_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t26_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t26_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t26_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t26_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t26_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t26_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t27_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t27_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t27_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t27_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t27_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t27_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t28_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t28_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t28_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t28_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t28_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t28_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t30_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t30_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t30_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t30_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t30_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t30_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t31_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t31_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t31_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t31_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t31_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t31_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t36_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t36_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t36_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t36_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t36_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t36_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t36_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t36_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t36_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t36_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t36_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t36_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t36_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t36_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t37_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t37_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t37_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t37_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t37_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t37_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t37_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t37_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t37_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t37_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t37_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t37_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t37_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t37_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t38_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t38_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t38_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t38_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t38_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t38_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t38_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t38_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t38_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t38_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t38_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t38_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t38_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t38_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t38_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t38_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t38_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t38_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW02_t38_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW02_t38_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t15_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t15_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t15_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t15_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t15_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t15_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t16_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t16_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t16_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t16_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t16_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t16_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t17_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t17_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t17_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t17_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t17_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t17_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t20_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t20_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t20_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t20_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t20_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t20_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t23_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t23_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t23_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t23_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t23_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t23_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t24_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t24_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t24_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t24_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t24_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t24_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t25_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t25_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t25_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t25_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t25_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t25_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t26_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t26_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t26_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t26_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t26_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t26_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t27_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t27_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t27_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t27_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t27_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t27_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t28_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t28_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t28_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t28_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t28_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t28_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t30_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t30_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t30_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t30_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t30_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t30_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t31_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t31_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t31_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t31_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t31_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t31_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t36_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t36_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t36_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t36_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t36_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t36_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t36_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t36_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t36_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t36_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t36_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t36_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t36_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t36_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t37_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t37_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t37_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t37_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t37_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t37_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t37_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t37_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t37_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t37_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t37_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t37_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t37_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t37_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t38_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t38_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t38_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t38_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t38_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t38_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t38_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t38_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t38_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t38_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t38_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t38_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t38_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t38_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t38_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t38_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t38_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t38_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW03_t38_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW03_t38_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t15_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t15_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t15_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t15_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t15_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t15_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t16_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t16_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t16_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t16_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t16_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t16_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t17_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t17_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t17_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t17_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t17_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t17_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t20_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t20_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t20_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t20_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t20_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t20_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t23_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t23_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t23_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t23_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t23_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t23_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t24_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t24_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t24_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t24_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t24_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t24_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t25_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t25_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t25_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t25_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t25_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t25_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t26_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t26_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t26_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t26_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t26_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t26_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t27_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t27_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t27_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t27_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t27_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t27_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t28_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t28_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t28_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t28_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t28_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t28_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t30_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t30_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t30_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t30_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t30_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t30_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t31_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t31_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t31_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t31_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t31_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t31_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t36_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t36_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t36_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t36_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t36_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t36_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t36_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t36_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t36_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t36_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t36_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t36_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t36_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t36_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t37_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t37_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t37_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t37_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t37_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t37_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t37_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t37_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t37_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t37_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t37_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t37_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t37_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t37_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t38_p0 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t38_p0 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t38_p1 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t38_p1 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t38_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t38_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t38_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t38_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t38_p4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t38_p4 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t38_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t38_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t38_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t38_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t38_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t38_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t38_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t38_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3a_load_accept_BW04_t38_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3a_load_accept_BW04_t38_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW01_t47_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW01_t47_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW01_t47_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW01_t47_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW01_t47_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW01_t47_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW01_t47_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW01_t47_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW02_t47_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW02_t47_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW02_t47_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW02_t47_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW02_t47_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW02_t47_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW02_t47_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW02_t47_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW03_t47_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW03_t47_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW03_t47_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW03_t47_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW03_t47_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW03_t47_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW03_t47_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW03_t47_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW04_t47_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW04_t47_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW04_t47_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW04_t47_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW04_t47_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW04_t47_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW04_t47_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3c_load_price_clear_BW04_t47_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3d_off_price_clear_BW01_t38_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3d_off_price_clear_BW01_t38_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3d_off_price_clear_BW01_t38_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3d_off_price_clear_BW01_t38_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3d_off_price_clear_BW01_t38_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3d_off_price_clear_BW01_t38_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3d_off_price_clear_BW01_t38_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3d_off_price_clear_BW01_t38_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3d_off_price_clear_BW02_t38_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3d_off_price_clear_BW02_t38_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3d_off_price_clear_BW02_t38_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3d_off_price_clear_BW02_t38_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3d_off_price_clear_BW02_t38_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3d_off_price_clear_BW02_t38_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3d_off_price_clear_BW02_t38_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3d_off_price_clear_BW02_t38_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3d_off_price_clear_BW03_t38_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3d_off_price_clear_BW03_t38_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3d_off_price_clear_BW03_t38_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3d_off_price_clear_BW03_t38_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3d_off_price_clear_BW03_t38_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3d_off_price_clear_BW03_t38_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3d_off_price_clear_BW03_t38_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3d_off_price_clear_BW03_t38_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3d_off_price_clear_BW04_t38_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3d_off_price_clear_BW04_t38_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C3d_off_price_clear_BW04_t38_p7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3d_off_price_clear_BW04_t38_p7 moderately to leave buffer against forecast error

  🟢 [LOW] C3d_off_price_clear_BW04_t38_p8 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3d_off_price_clear_BW04_t38_p8 moderately to leave buffer against forecast error

  🟢 [LOW] C3d_off_price_clear_BW04_t38_p9 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C3d_off_price_clear_BW04_t38_p9 moderately to leave buffer against forecast error

  🟢 [LOW] C3c_load_price_clear_BW01_t20_p0 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW01_t20_p0 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW01_t20_p1 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW01_t20_p1 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW01_t20_p2 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW01_t20_p2 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW02_t20_p0 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW02_t20_p0 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW02_t20_p1 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW02_t20_p1 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW02_t20_p2 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW02_t20_p2 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW03_t20_p0 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW03_t20_p0 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW03_t20_p1 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW03_t20_p1 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW03_t20_p2 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW03_t20_p2 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW04_t20_p0 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW04_t20_p0 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW04_t20_p1 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW04_t20_p1 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW04_t20_p2 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW04_t20_p2 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW01_t37_p6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW01_t37_p6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW01_t37_p7 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW01_t37_p7 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW01_t37_p8 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW01_t37_p8 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW01_t37_p9 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW01_t37_p9 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW02_t37_p6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW02_t37_p6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW02_t37_p7 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW02_t37_p7 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW02_t37_p8 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW02_t37_p8 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW02_t37_p9 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW02_t37_p9 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW03_t37_p6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW03_t37_p6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW03_t37_p7 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW03_t37_p7 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW03_t37_p8 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW03_t37_p8 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW03_t37_p9 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW03_t37_p9 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW04_t37_p6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW04_t37_p6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW04_t37_p7 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW04_t37_p7 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW04_t37_p8 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW04_t37_p8 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW04_t37_p9 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3c_load_price_clear_BW04_t37_p9 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW02_t13_p0 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW02_t13_p0 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW02_t13_p1 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW02_t13_p1 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW02_t13_p2 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW02_t13_p2 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW02_t32_p0 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW02_t32_p0 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW02_t32_p1 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW02_t32_p1 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW02_t32_p2 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW02_t32_p2 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW02_t34_p0 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW02_t34_p0 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW02_t34_p1 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW02_t34_p1 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW02_t34_p2 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW02_t34_p2 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW03_t13_p0 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW03_t13_p0 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW03_t13_p1 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW03_t13_p1 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW03_t13_p2 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW03_t13_p2 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW03_t32_p0 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW03_t32_p0 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW03_t32_p1 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW03_t32_p1 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW03_t32_p2 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW03_t32_p2 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW03_t34_p0 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW03_t34_p0 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW03_t34_p1 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW03_t34_p1 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW03_t34_p2 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW03_t34_p2 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW04_t13_p0 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW04_t13_p0 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW04_t13_p1 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW04_t13_p1 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW04_t13_p2 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW04_t13_p2 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW04_t32_p0 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW04_t32_p0 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW04_t32_p1 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW04_t32_p1 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW04_t32_p2 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW04_t32_p2 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW04_t34_p0 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW04_t34_p0 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW04_t34_p1 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW04_t34_p1 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW04_t34_p2 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW04_t34_p2 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW01_t13_p0 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW01_t13_p0 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW01_t13_p1 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW01_t13_p1 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW01_t13_p2 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW01_t13_p2 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW01_t32_p0 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW01_t32_p0 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW01_t32_p1 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW01_t32_p1 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW01_t32_p2 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW01_t32_p2 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW01_t34_p0 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW01_t34_p0 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW01_t34_p1 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW01_t34_p1 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3a_load_accept_BW01_t34_p2 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3a_load_accept_BW01_t34_p2 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3d_off_price_clear_BW01_t33_p6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3d_off_price_clear_BW01_t33_p6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3d_off_price_clear_BW01_t33_p7 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3d_off_price_clear_BW01_t33_p7 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3d_off_price_clear_BW01_t33_p8 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3d_off_price_clear_BW01_t33_p8 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3d_off_price_clear_BW01_t33_p9 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3d_off_price_clear_BW01_t33_p9 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3d_off_price_clear_BW02_t33_p6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3d_off_price_clear_BW02_t33_p6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3d_off_price_clear_BW02_t33_p7 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3d_off_price_clear_BW02_t33_p7 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3d_off_price_clear_BW02_t33_p8 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3d_off_price_clear_BW02_t33_p8 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3d_off_price_clear_BW02_t33_p9 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3d_off_price_clear_BW02_t33_p9 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3d_off_price_clear_BW03_t33_p6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3d_off_price_clear_BW03_t33_p6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3d_off_price_clear_BW03_t33_p7 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3d_off_price_clear_BW03_t33_p7 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3d_off_price_clear_BW03_t33_p8 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3d_off_price_clear_BW03_t33_p8 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3d_off_price_clear_BW03_t33_p9 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3d_off_price_clear_BW03_t33_p9 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3d_off_price_clear_BW04_t33_p6 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3d_off_price_clear_BW04_t33_p6 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3d_off_price_clear_BW04_t33_p7 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3d_off_price_clear_BW04_t33_p7 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3d_off_price_clear_BW04_t33_p8 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3d_off_price_clear_BW04_t33_p8 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3d_off_price_clear_BW04_t33_p9 (sensitivity=0.360)
    Evidence: The actual scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error hid the need for this constraint
    -> [Tighten] Add a safety margin to C3d_off_price_clear_BW04_t33_p9 to prevent forecast error from causing the constraint to be overlooked

  🟢 [LOW] C3c_load_price_clear_BW01_t10_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t10_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t10_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t10_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t11_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t11_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t11_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t11_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t13_p0 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t13_p1 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t13_p2 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t2_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t2_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t2_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t2_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t32_p0 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t32_p1 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t32_p2 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t34_p0 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t34_p1 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t34_p2 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t36_p0 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t36_p1 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t36_p2 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t37_p0 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t37_p1 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t37_p2 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t3_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t3_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t3_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t3_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t44_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t44_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t44_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t44_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t46_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t46_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t46_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t46_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t4_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t4_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t4_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t4_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t5_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t5_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t5_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t5_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t6_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t6_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t6_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t6_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t7_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t7_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t7_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t7_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t8_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t8_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t8_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t8_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t9_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t9_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t9_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW01_t9_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t10_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t10_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t10_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t10_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t11_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t11_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t11_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t11_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t13_p0 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t13_p1 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t13_p2 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t2_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t2_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t2_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t2_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t32_p0 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t32_p1 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t32_p2 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t34_p0 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t34_p1 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t34_p2 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t36_p0 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t36_p1 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t36_p2 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t37_p0 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t37_p1 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t37_p2 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t3_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t3_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t3_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t3_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t44_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t44_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t44_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t44_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t46_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t46_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t46_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t46_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t4_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t4_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t4_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t4_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t5_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t5_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t5_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t5_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t6_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t6_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t6_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t6_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t7_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t7_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t7_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t7_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t8_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t8_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t8_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t8_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t9_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t9_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t9_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW02_t9_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t10_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t10_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t10_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t10_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t11_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t11_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t11_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t11_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t13_p0 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t13_p1 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t13_p2 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t2_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t2_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t2_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t2_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t32_p0 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t32_p1 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t32_p2 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t34_p0 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t34_p1 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t34_p2 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t36_p0 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t36_p1 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t36_p2 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t37_p0 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t37_p1 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t37_p2 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t3_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t3_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t3_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t3_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t44_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t44_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t44_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t44_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t46_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t46_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t46_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t46_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t4_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t4_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t4_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t4_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t5_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t5_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t5_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t5_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t6_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t6_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t6_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t6_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t7_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t7_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t7_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t7_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t8_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t8_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t8_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t8_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t9_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t9_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t9_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW03_t9_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t10_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t10_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t10_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t10_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t11_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t11_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t11_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t11_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t13_p0 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t13_p1 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t13_p2 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t2_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t2_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t2_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t2_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t32_p0 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t32_p1 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t32_p2 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t34_p0 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t34_p1 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t34_p2 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t36_p0 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t36_p1 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t36_p2 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t37_p0 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t37_p1 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t37_p2 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t3_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t3_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t3_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t3_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t44_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t44_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t44_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t44_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t46_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t46_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t46_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t46_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t4_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t4_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t4_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t4_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t5_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t5_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t5_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t5_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t6_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t6_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t6_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t6_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t7_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t7_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t7_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t7_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t8_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t8_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t8_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t8_p9 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t9_p6 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t9_p7 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t9_p8 (sensitivity=0.300)

  🟢 [LOW] C3c_load_price_clear_BW04_t9_p9 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW01_t25_p6 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW01_t25_p7 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW01_t25_p8 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW01_t25_p9 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW01_t26_p6 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW01_t26_p7 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW01_t26_p8 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW01_t26_p9 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW01_t27_p6 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW01_t27_p7 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW01_t27_p8 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW01_t27_p9 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW01_t28_p6 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW01_t28_p7 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW01_t28_p8 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW01_t28_p9 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW02_t25_p6 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW02_t25_p7 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW02_t25_p8 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW02_t25_p9 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW02_t26_p6 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW02_t26_p7 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW02_t26_p8 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW02_t26_p9 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW02_t27_p6 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW02_t27_p7 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW02_t27_p8 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW02_t27_p9 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW02_t28_p6 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW02_t28_p7 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW02_t28_p8 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW02_t28_p9 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW03_t25_p6 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW03_t25_p7 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW03_t25_p8 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW03_t25_p9 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW03_t26_p6 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW03_t26_p7 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW03_t26_p8 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW03_t26_p9 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW03_t27_p6 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW03_t27_p7 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW03_t27_p8 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW03_t27_p9 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW03_t28_p6 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW03_t28_p7 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW03_t28_p8 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW03_t28_p9 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW04_t25_p6 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW04_t25_p7 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW04_t25_p8 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW04_t25_p9 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW04_t26_p6 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW04_t26_p7 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW04_t26_p8 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW04_t26_p9 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW04_t27_p6 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW04_t27_p7 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW04_t27_p8 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW04_t27_p9 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW04_t28_p6 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW04_t28_p7 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW04_t28_p8 (sensitivity=0.300)

  🟢 [LOW] C3d_off_price_clear_BW04_t28_p9 (sensitivity=0.300)

[Overall Diagnosis]
  The strategy model is robust to forecast error, and the objective is almost unaffected

============================================================
