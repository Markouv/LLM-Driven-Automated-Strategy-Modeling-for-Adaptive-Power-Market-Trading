
============================================================
Batch Attribution Analysis Report
============================================================

[Per-Period Objective Summary] (10 periods)
  20260101: objective_diff=+0.00, top_constraint=C3a_load_accept_BW01_t15_p0, worst_forecast=P_E_hat
  20260102: objective_diff=-116,952.29, top_constraint=C15_ramp_up_BW01_t36, worst_forecast=P_E_hat
  20260103: objective_diff=-32,389.34, top_constraint=C15_ramp_up_BW01_t35, worst_forecast=P_E_hat
  20260104: objective_diff=-111,539.96, top_constraint=C11_load_mono_BW01_p2, worst_forecast=P_E_hat
  20260105: objective_diff=-482,808.92, top_constraint=C15_ramp_up_BW02_t31, worst_forecast=P_E_hat
  20260106: objective_diff=+508,798.70, top_constraint=C15_ramp_up_BW01_t33, worst_forecast=P_E_hat
  20260107: objective_diff=+278,631.98, top_constraint=C15_ramp_up_BW01_t35, worst_forecast=P_E_hat
  20260108: objective_diff=+142,234.47, top_constraint=C11_load_mono_BW01_p5, worst_forecast=P_E_hat
  20260109: objective_diff=-73,232.26, top_constraint=C15_ramp_up_BW01_t34, worst_forecast=P_E_hat
  20260110: objective_diff=-474,259.95, top_constraint=C15_ramp_up_BW01_t31, worst_forecast=P_E_hat

============================================================
Batch Attribution Summary
============================================================

[High-Frequency Sensitive Constraints Across Periods] (10 periods)

[Objective Difference Statistics]
  Mean: -36151.76
  Standard deviation: 304454.16
  Max: +508798.70
  Min: -482808.92

[Batch Forecast Bias Summary]
  P_E_hat: avg_MAE=16.92, avg_RMSE=23.59, avg_MBE=-3.10, normal_ratio=0.10, heavy_tail_ratio=0.90, worst_grade=失效
  P_AS_hat[:,6]: avg_MAE=4.05, avg_RMSE=5.71, avg_MBE=+2.13, normal_ratio=0.20, heavy_tail_ratio=1.00, worst_grade=失效
  P_AS_hat[:,7]: avg_MAE=3.62, avg_RMSE=5.18, avg_MBE=+3.38, normal_ratio=0.00, heavy_tail_ratio=1.00, worst_grade=失效
  P_AS_hat: avg_MAE=0.90, avg_RMSE=2.57, avg_MBE=+0.67, normal_ratio=0.00, heavy_tail_ratio=1.00, worst_grade=失效
  P_AS_hat[:,0]: avg_MAE=0.31, avg_RMSE=0.63, avg_MBE=+0.29, normal_ratio=0.00, heavy_tail_ratio=1.00, worst_grade=失效
  P_AS_hat[:,8]: avg_MAE=0.25, avg_RMSE=0.49, avg_MBE=+0.23, normal_ratio=0.00, heavy_tail_ratio=1.00, worst_grade=失效
  P_AS_hat[:,3]: avg_MAE=0.26, avg_RMSE=0.41, avg_MBE=+0.24, normal_ratio=0.00, heavy_tail_ratio=0.90, worst_grade=失效
  P_AS_hat[:,1]: avg_MAE=0.17, avg_RMSE=0.25, avg_MBE=+0.15, normal_ratio=0.00, heavy_tail_ratio=0.90, worst_grade=失效
  P_AS_hat[:,5]: avg_MAE=0.15, avg_RMSE=0.24, avg_MBE=+0.12, normal_ratio=0.00, heavy_tail_ratio=0.80, worst_grade=失效
  P_AS_hat[:,2]: avg_MAE=0.08, avg_RMSE=0.13, avg_MBE=+0.07, normal_ratio=0.00, heavy_tail_ratio=0.90, worst_grade=失效

[Per-Period Forecast Bias Highlights]
  20260101: worst_by_rmse=P_E_hat, non_normal=11, heavy_tail=10, unreliable=12
  20260102: worst_by_rmse=P_E_hat, non_normal=10, heavy_tail=10, unreliable=12
  20260103: worst_by_rmse=P_E_hat, non_normal=12, heavy_tail=11, unreliable=12
  20260104: worst_by_rmse=P_E_hat, non_normal=12, heavy_tail=12, unreliable=12
  20260105: worst_by_rmse=P_E_hat, non_normal=12, heavy_tail=12, unreliable=12
  20260106: worst_by_rmse=P_E_hat, non_normal=11, heavy_tail=12, unreliable=12
  20260107: worst_by_rmse=P_E_hat, non_normal=12, heavy_tail=12, unreliable=12
  20260108: worst_by_rmse=P_E_hat, non_normal=12, heavy_tail=8, unreliable=12
  20260109: worst_by_rmse=P_E_hat, non_normal=12, heavy_tail=12, unreliable=12
  20260110: worst_by_rmse=P_E_hat, non_normal=11, heavy_tail=12, unreliable=12

============================================================
