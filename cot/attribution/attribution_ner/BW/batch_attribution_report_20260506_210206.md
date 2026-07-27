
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

[Per-Period Optimization Attribution Details]

  Period: 20260101
    Overall diagnosis: The strategy model is robust to forecast error, and the objective is almost unaffected
    Top sensitive constraints:
      - C3a_load_accept_BW01_t15_p0: score=0.360, priority=LOW, binding_change=+1, dual_max_change=0.00
      - C3a_load_accept_BW01_t15_p1: score=0.360, priority=LOW, binding_change=+1, dual_max_change=0.00
      - C3a_load_accept_BW01_t15_p2: score=0.360, priority=LOW, binding_change=+1, dual_max_change=0.00
    Decision change attribution:
      - accept_load: max_change=1.00, mean_change=0.14, dominant_constraint=unknown (0.0%)
      - p_load: max_change=0.00, mean_change=0.00, dominant_constraint=unknown (0.0%)
      - p_off: max_change=0.00, mean_change=0.00, dominant_constraint=unknown (0.0%)

[Per-Period Forecast Bias Highlights]
  20260101: worst_by_rmse=P_E_hat, non_normal=1, heavy_tail=1, unreliable=1

============================================================
