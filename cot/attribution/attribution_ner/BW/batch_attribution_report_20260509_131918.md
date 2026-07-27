
============================================================
Batch Attribution Analysis Report
============================================================

[Per-Period Objective Summary] (31 periods)
  20250701: objective_diff=+640,925.65, top_constraint=C3c_load_price_clear_BW01_t9_p7, worst_forecast=P_E_hat
  20250702: objective_diff=+840,425.06, top_constraint=C11_load_mono_BW01_p3, worst_forecast=P_E_hat
  20250703: objective_diff=-1,342,828.60, top_constraint=C22a_en_lb_BW02_t24_f2, worst_forecast=P_E_hat
  20250704: objective_diff=+294,929.74, top_constraint=C11_load_mono_BW01_p7, worst_forecast=P_E_hat
  20250705: objective_diff=+1,080,809.57, top_constraint=C11_load_mono_BW01_p4, worst_forecast=P_E_hat
  20250706: objective_diff=-2,672.96, top_constraint=C15_ramp_up_BW01_t11, worst_forecast=P_E_hat
  20250707: objective_diff=+97,374.65, top_constraint=C11_load_mono_BW01_p4, worst_forecast=P_E_hat
  20250708: objective_diff=+1,289,520.16, top_constraint=C11_load_mono_BW01_p5, worst_forecast=P_E_hat
  20250709: objective_diff=+1,321,699.03, top_constraint=C11_load_mono_BW01_p3, worst_forecast=P_E_hat
  20250710: objective_diff=+622,160.39, top_constraint=C11_load_mono_BW01_p2, worst_forecast=P_E_hat
  20250711: objective_diff=+21,599.85, top_constraint=C15_ramp_up_BW01_t11, worst_forecast=P_E_hat
  20250712: objective_diff=+1,240,722.32, top_constraint=C15_ramp_up_BW01_t34, worst_forecast=P_E_hat
  20250713: objective_diff=+1,353,171.15, top_constraint=C11_load_mono_BW01_p2, worst_forecast=P_E_hat
  20250714: objective_diff=-393,299.69, top_constraint=C15_ramp_up_BW01_t11, worst_forecast=P_E_hat
  20250715: objective_diff=+618,242.12, top_constraint=C23_raise_ramp_BW01_t10_f2, worst_forecast=P_E_hat
  20250716: objective_diff=+532,397.38, top_constraint=C15_ramp_up_BW01_t34, worst_forecast=P_E_hat
  20250717: objective_diff=-366,651.81, top_constraint=C11_load_mono_BW01_p7, worst_forecast=P_E_hat
  20250718: objective_diff=+1,513,935.86, top_constraint=C15_ramp_up_BW01_t32, worst_forecast=P_E_hat
  20250719: objective_diff=+1,593,341.62, top_constraint=C15_ramp_up_BW01_t34, worst_forecast=P_E_hat
  20250720: objective_diff=+1,505,855.25, top_constraint=C15_ramp_up_BW01_t34, worst_forecast=P_E_hat
  20250721: objective_diff=+749,315.97, top_constraint=C11_load_mono_BW01_p4, worst_forecast=P_E_hat
  20250722: objective_diff=+738,391.65, top_constraint=C15_ramp_up_BW01_t15, worst_forecast=P_E_hat
  20250723: objective_diff=+915,615.79, top_constraint=C11_load_mono_BW01_p4, worst_forecast=P_E_hat
  20250724: objective_diff=+1,171,933.83, top_constraint=C15_ramp_up_BW01_t11, worst_forecast=P_E_hat
  20250725: objective_diff=+1,037,085.64, top_constraint=C11_load_mono_BW01_p7, worst_forecast=P_E_hat
  20250726: objective_diff=+865,705.22, top_constraint=C11_load_mono_BW01_p5, worst_forecast=P_E_hat
  20250727: objective_diff=+526,385.11, top_constraint=C11_load_mono_BW01_p4, worst_forecast=P_E_hat
  20250728: objective_diff=+797,514.29, top_constraint=C15_ramp_up_BW01_t1, worst_forecast=P_E_hat
  20250729: objective_diff=+113,351.70, top_constraint=C11_load_mono_BW01_p5, worst_forecast=P_E_hat
  20250730: objective_diff=+539,512.61, top_constraint=C11_load_mono_BW01_p4, worst_forecast=P_E_hat
  20250731: objective_diff=-236,502.61, top_constraint=C11_load_mono_BW01_p4, worst_forecast=P_E_hat

[Optimization Model Attribution Across Periods]

============================================================
Batch Attribution Summary
============================================================

[High-Frequency Sensitive Constraints Across Periods] (31 periods)

[Objective Difference Statistics]
  Mean: +634837.61
  Standard deviation: 666549.74
  Max: +1593341.62
  Min: -1342828.60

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
    objective_pred: 8.02619e+06
    objective_true: 8.66711e+06
    objective_diff: 640926
    objective_diff_pct: 7.99
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C3c_load_price_clear_BW01_t9_p7
    top_sensitivity_score: 0.36
    total_binding_change: 24
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 40.71
    overall_diagnosis: P_E_hat has the largest systematic bias (-10.08) and is the main trigger of constraint sensitivity
    top1_constraint: C3c_load_price_clear_BW01_t9_p7
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C3c_load_price_clear_BW01_t9_p8
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C3c_load_price_clear_BW01_t9_p9
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250702
    objective_pred: 3.53466e+06
    objective_true: 4.37508e+06
    objective_diff: 840425
    objective_diff_pct: 23.78
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p3
    top_sensitivity_score: 0.36
    total_binding_change: 1739
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 33.9
    overall_diagnosis: P_E_hat has the largest systematic bias (-16.35) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p3
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p6
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p3
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250703
    objective_pred: 7.86466e+06
    objective_true: 6.52183e+06
    objective_diff: -1.34283e+06
    objective_diff_pct: -17.07
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C22a_en_lb_BW02_t24_f2
    top_sensitivity_score: 0.36
    total_binding_change: 427
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 46.1
    overall_diagnosis: P_E_hat has the largest systematic bias (+19.89) and is the main trigger of constraint sensitivity
    top1_constraint: C22a_en_lb_BW02_t24_f2
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C22a_en_lb_BW02_t24_f4
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C22a_en_lb_BW02_t24_f6
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250704
    objective_pred: 5.72088e+06
    objective_true: 6.01581e+06
    objective_diff: 294930
    objective_diff_pct: 5.16
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p7
    top_sensitivity_score: 0.36
    total_binding_change: 2170
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 35.79
    overall_diagnosis: P_E_hat has the largest systematic bias (-9.59) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p7
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW02_p7
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW03_p7
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250705
    objective_pred: 2.01637e+06
    objective_true: 3.09718e+06
    objective_diff: 1.08081e+06
    objective_diff_pct: 53.6
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p4
    top_sensitivity_score: 0.36
    total_binding_change: 2068
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 28.3
    overall_diagnosis: P_E_hat has the largest systematic bias (-18.72) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p4
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p6
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p4
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250706
    objective_pred: 2.83897e+06
    objective_true: 2.8363e+06
    objective_diff: -2672.96
    objective_diff_pct: -0.09
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t11
    top_sensitivity_score: 0.36
    total_binding_change: 1286
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 22.89
    overall_diagnosis: P_E_hat has the largest systematic bias (-3.95) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t11
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW01_t33
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW01_t34
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250707
    objective_pred: 3.90146e+06
    objective_true: 3.99883e+06
    objective_diff: 97374.6
    objective_diff_pct: 2.5
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p4
    top_sensitivity_score: 0.36
    total_binding_change: 1213
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 31.87
    overall_diagnosis: P_E_hat has the largest systematic bias (-3.89) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p4
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p6
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p4
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250708
    objective_pred: 1.99135e+06
    objective_true: 3.28087e+06
    objective_diff: 1.28952e+06
    objective_diff_pct: 64.76
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p5
    top_sensitivity_score: 0.36
    total_binding_change: 2120
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 27.91
    overall_diagnosis: P_E_hat has the largest systematic bias (-24.79) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p5
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p7
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p5
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250709
    objective_pred: 1.11596e+06
    objective_true: 2.43766e+06
    objective_diff: 1.3217e+06
    objective_diff_pct: 118.44
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p3
    top_sensitivity_score: 0.36
    total_binding_change: 2205
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 32.06
    overall_diagnosis: P_E_hat has the largest systematic bias (-30.65) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p3
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p6
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p3
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250710
    objective_pred: 967927
    objective_true: 1.59009e+06
    objective_diff: 622160
    objective_diff_pct: 64.28
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p2
    top_sensitivity_score: 0.36
    total_binding_change: 1862
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 28.16
    overall_diagnosis: P_E_hat has the largest systematic bias (-18.70) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p2
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p5
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p2
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250711
    objective_pred: 1.50369e+06
    objective_true: 1.52529e+06
    objective_diff: 21599.8
    objective_diff_pct: 1.44
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t11
    top_sensitivity_score: 0.36
    total_binding_change: 2014
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 23.49
    overall_diagnosis: P_E_hat has the largest systematic bias (-7.41) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t11
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW01_t12
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW01_t34
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250712
    objective_pred: 1.42454e+06
    objective_true: 2.66526e+06
    objective_diff: 1.24072e+06
    objective_diff_pct: 87.1
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t34
    top_sensitivity_score: 0.36
    total_binding_change: 1289
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 23.58
    overall_diagnosis: P_E_hat has the largest systematic bias (-23.45) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t34
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW01_t35
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW01_t45
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250713
    objective_pred: 139721
    objective_true: 1.49289e+06
    objective_diff: 1.35317e+06
    objective_diff_pct: 968.48
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p2
    top_sensitivity_score: 0.36
    total_binding_change: 1972
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 32.43
    overall_diagnosis: P_E_hat has the largest systematic bias (-32.01) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p2
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p5
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p2
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250714
    objective_pred: 2.7542e+06
    objective_true: 2.3609e+06
    objective_diff: -393300
    objective_diff_pct: -14.28
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t11
    top_sensitivity_score: 0.36
    total_binding_change: 1049
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 30.77
    overall_diagnosis: P_E_hat has the largest systematic bias (+1.48) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t11
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW01_t12
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW01_t35
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250715
    objective_pred: 3.77438e+06
    objective_true: 4.39262e+06
    objective_diff: 618242
    objective_diff_pct: 16.38
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C23_raise_ramp_BW01_t10_f2
    top_sensitivity_score: 0.36
    total_binding_change: 1179
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 28.98
    overall_diagnosis: P_E_hat has the largest systematic bias (-10.06) and is the main trigger of constraint sensitivity
    top1_constraint: C23_raise_ramp_BW01_t10_f2
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C23_raise_ramp_BW01_t10_f4
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C23_raise_ramp_BW01_t10_f6
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250716
    objective_pred: 3.11393e+06
    objective_true: 3.64633e+06
    objective_diff: 532397
    objective_diff_pct: 17.1
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t34
    top_sensitivity_score: 0.36
    total_binding_change: 772
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 23.41
    overall_diagnosis: P_E_hat has the largest systematic bias (-12.59) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t34
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW01_t35
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW02_t34
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250717
    objective_pred: 4.04701e+06
    objective_true: 3.68035e+06
    objective_diff: -366652
    objective_diff_pct: -9.06
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p7
    top_sensitivity_score: 0.36
    total_binding_change: 2677
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 34.67
    overall_diagnosis: P_E_hat has the largest systematic bias (+2.26) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p7
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW02_p7
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW03_p7
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250718
    objective_pred: 3.33684e+06
    objective_true: 4.85077e+06
    objective_diff: 1.51394e+06
    objective_diff_pct: 45.37
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t32
    top_sensitivity_score: 0.36
    total_binding_change: 1416
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 30.4
    overall_diagnosis: P_E_hat has the largest systematic bias (-26.88) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t32
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW01_t33
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW01_t34
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250719
    objective_pred: 1.04505e+06
    objective_true: 2.63839e+06
    objective_diff: 1.59334e+06
    objective_diff_pct: 152.47
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t34
    top_sensitivity_score: 0.36
    total_binding_change: 1880
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 32.82
    overall_diagnosis: P_E_hat has the largest systematic bias (-32.82) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t34
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW01_t35
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW02_t34
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250720
    objective_pred: 947010
    objective_true: 2.45287e+06
    objective_diff: 1.50586e+06
    objective_diff_pct: 159.01
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t34
    top_sensitivity_score: 0.36
    total_binding_change: 1649
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 29.09
    overall_diagnosis: P_E_hat has the largest systematic bias (-28.65) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t34
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW01_t35
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW02_t34
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250721
    objective_pred: 622096
    objective_true: 1.37141e+06
    objective_diff: 749316
    objective_diff_pct: 120.45
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p4
    top_sensitivity_score: 0.36
    total_binding_change: 2242
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 23
    overall_diagnosis: P_E_hat has the largest systematic bias (-19.26) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p4
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p6
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p4
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250722
    objective_pred: 383080
    objective_true: 1.12147e+06
    objective_diff: 738392
    objective_diff_pct: 192.75
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t15
    top_sensitivity_score: 0.36
    total_binding_change: 1432
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 21.58
    overall_diagnosis: P_E_hat has the largest systematic bias (-19.02) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t15
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW01_t34
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW01_t35
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250723
    objective_pred: 1.37462e+06
    objective_true: 2.29024e+06
    objective_diff: 915616
    objective_diff_pct: 66.61
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p4
    top_sensitivity_score: 0.36
    total_binding_change: 2030
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 22.95
    overall_diagnosis: P_E_hat has the largest systematic bias (-21.09) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p4
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p6
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p4
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250724
    objective_pred: 1.53275e+06
    objective_true: 2.70468e+06
    objective_diff: 1.17193e+06
    objective_diff_pct: 76.46
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t11
    top_sensitivity_score: 0.36
    total_binding_change: 834
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 25.9
    overall_diagnosis: P_E_hat has the largest systematic bias (-25.04) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t11
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW01_t12
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW01_t13
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250725
    objective_pred: 929253
    objective_true: 1.96634e+06
    objective_diff: 1.03709e+06
    objective_diff_pct: 111.6
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p7
    top_sensitivity_score: 0.36
    total_binding_change: 3538
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 29.34
    overall_diagnosis: P_E_hat has the largest systematic bias (-24.23) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p7
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW02_p7
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW03_p7
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250726
    objective_pred: 702568
    objective_true: 1.56827e+06
    objective_diff: 865705
    objective_diff_pct: 123.22
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p5
    top_sensitivity_score: 0.36
    total_binding_change: 2169
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 18.92
    overall_diagnosis: P_E_hat has the largest systematic bias (-17.27) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p5
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p7
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p5
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250727
    objective_pred: 64498.5
    objective_true: 590884
    objective_diff: 526385
    objective_diff_pct: 816.12
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p4
    top_sensitivity_score: 0.36
    total_binding_change: 1991
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 20.36
    overall_diagnosis: P_E_hat has the largest systematic bias (-19.46) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p4
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p6
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p4
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250728
    objective_pred: 1.44254e+06
    objective_true: 2.24005e+06
    objective_diff: 797514
    objective_diff_pct: 55.29
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C15_ramp_up_BW01_t1
    top_sensitivity_score: 0.36
    total_binding_change: 1484
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 27.2
    overall_diagnosis: P_E_hat has the largest systematic bias (-19.17) and is the main trigger of constraint sensitivity
    top1_constraint: C15_ramp_up_BW01_t1
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C15_ramp_up_BW01_t13
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C15_ramp_up_BW01_t14
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250729
    objective_pred: 7.07462e+06
    objective_true: 7.18797e+06
    objective_diff: 113352
    objective_diff_pct: 1.6
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p5
    top_sensitivity_score: 0.36
    total_binding_change: 1533
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 50.82
    overall_diagnosis: P_E_hat has the largest systematic bias (-4.05) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p5
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p7
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p5
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250730
    objective_pred: 4.42976e+06
    objective_true: 4.96927e+06
    objective_diff: 539513
    objective_diff_pct: 12.18
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p4
    top_sensitivity_score: 0.36
    total_binding_change: 1263
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 28.76
    overall_diagnosis: P_E_hat has the largest systematic bias (-9.89) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p4
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p6
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p4
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

  Period: 20250731
    objective_pred: 5.07779e+06
    objective_true: 4.84129e+06
    objective_diff: -236503
    objective_diff_pct: -4.66
    n_high_sensitivity_constraints: 0
    n_medium_sensitivity_constraints: 0
    top_sensitive_constraint: C11_load_mono_BW01_p4
    top_sensitivity_score: 0.36
    total_binding_change: 2127
    worst_forecast_variable: P_E_hat
    worst_forecast_mae: 39.22
    overall_diagnosis: P_E_hat has the largest systematic bias (-1.84) and is the main trigger of constraint sensitivity
    top1_constraint: C11_load_mono_BW01_p4
    top1_sensitivity: 0.36
    top1_binding_change: 1
    top1_dual_max_change: 0
    top2_constraint: C11_load_mono_BW01_p6
    top2_sensitivity: 0.36
    top2_binding_change: 1
    top2_dual_max_change: 0
    top3_constraint: C11_load_mono_BW02_p4
    top3_sensitivity: 0.36
    top3_binding_change: 1
    top3_dual_max_change: 0

[Detailed Attribution Reports for Top 6 Objective-Impact Periods]

------------------------------------------------------------
Detailed Attribution Report for Period 20250719 (|objective_diff|=1,593,341.62)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 1,045,048.93
  Actual scenario: 2,638,390.55
  Difference: +1,593,341.62 (+152.5%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C15_ramp_up_BW01_t34
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C15_ramp_up_BW01_t35
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C15_ramp_up_BW02_t34
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C15_ramp_up_BW02_t35
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C15_ramp_up_BW03_t34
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
    Maximum change: 1.00, mean change: 0.07
    Dominant constraint: unknown (contribution 0.0%)

  accept_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_as:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 240.00, mean change: 74.18
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 240.00, mean change: 7.42
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 1.04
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
    Maximum change: 240.00, mean change: 74.18
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 240.00, mean change: 74.18
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 7061.79, mean change: 2130.28
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 2.26
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.16
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 2915 suggestions

  🟢 [LOW] C15_ramp_up_BW01_t34 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t34 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t34 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t34 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t34 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t34 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t34 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t34 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t21_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t21_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t21_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t21_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t21_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t22_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t22_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t22_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t22_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t22_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t22_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t22_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t22_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t23_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t23_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t23_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t23_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t23_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t23_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t24_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t24_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t25_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t25_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t26_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t26_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t26_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t26_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t27_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t27_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t27_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t27_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t27_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t27_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t28_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t28_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t28_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t28_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t28_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t28_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t29_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t29_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t29_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t29_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t29_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t29_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t30_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t30_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t30_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t30_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t30_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t31_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t31_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t31_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t31_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t31_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t31_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t31_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t31_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t31_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t31_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t31_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t31_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t23_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t23_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t23_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t23_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t23_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t23_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t24_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t24_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t27_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t27_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t27_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t27_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t27_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t27_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t28_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t28_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t28_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t28_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t28_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t28_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t29_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t29_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t29_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t29_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t29_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t29_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t30_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t30_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t30_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t30_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t30_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t30_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t30_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t30_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t30_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t30_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t31_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t31_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t31_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t31_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t31_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t31_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t31_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t31_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t31_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t31_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t31_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t31_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t21_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t21_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t21_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t21_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t21_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t22_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t22_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t22_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t22_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t22_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t22_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t22_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t22_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t30_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t30_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t30_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t30_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t30_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t30_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t30_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t30_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t30_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t30_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t31_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t31_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t31_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t31_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t31_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t31_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t31_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t31_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t31_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t31_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t31_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t31_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t15_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t15_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t15_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t16_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t16_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t16_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t16_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t16_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t16_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t36_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t36_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t36_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t36_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t36_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t36_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t37_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t37_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t37_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t37_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t37_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t37_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t38_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t38_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t38_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t38_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t38_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t38_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t39_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t39_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t39_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t39_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t39_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t39_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t40_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t40_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t40_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t40_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t40_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t40_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t41_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t41_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t41_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t41_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t41_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t41_f6 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-32.82) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250718 (|objective_diff|=1,513,935.86)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 3,336,837.90
  Actual scenario: 4,850,773.76
  Difference: +1,513,935.86 (+45.4%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C15_ramp_up_BW01_t32
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C15_ramp_up_BW01_t33
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C15_ramp_up_BW01_t34
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C15_ramp_up_BW02_t32
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C15_ramp_up_BW02_t33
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
    Maximum change: 1.00, mean change: 0.10
    Dominant constraint: unknown (contribution 0.0%)

  accept_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_as:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 496.00, mean change: 99.82
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 496.00, mean change: 9.98
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 0.17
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
    Maximum change: 496.00, mean change: 99.82
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 496.00, mean change: 99.82
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 12224.74, mean change: 2568.36
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 1.67
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.14
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 2425 suggestions

  🟢 [LOW] C15_ramp_up_BW01_t32 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t32 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t33 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t33 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t34 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t34 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t32 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t32 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t33 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t33 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t34 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t34 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t32 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t32 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t33 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t33 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t34 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t34 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t32 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t32 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t33 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t33 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t34 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t34 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t22 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t22 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t22 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t22 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t22 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t22 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t21 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t21 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t22 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t22 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t23 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t23 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t24 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t24 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t28_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t28_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t28_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t28_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t28_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t28_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t29_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t29_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t29_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t29_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t29_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t29_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t30_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t30_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t28_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t28_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t28_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t28_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t28_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t28_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t29_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t29_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t29_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t29_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t29_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t29_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t30_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t30_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t30_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t30_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t25_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t25_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t25_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t25_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t25_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t25_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t25_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t25_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t25_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t25_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t26_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t26_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t26_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t26_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t26_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t26_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t26_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t26_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t26_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t26_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t26_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t26_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t27_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t27_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t27_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t27_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t27_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t27_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t27_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t27_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t27_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t27_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t27_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t27_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t28_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t28_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t28_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t28_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t28_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t28_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t28_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t28_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t28_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t28_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t28_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t28_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t29_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t29_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t29_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t29_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t29_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t29_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t29_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t29_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t29_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t29_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t29_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t29_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t30_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t30_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t30_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t30_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t30_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t30_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t30_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t30_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t30_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t30_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t0_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t0_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t0_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t0_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t0_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t0_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t11_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t11_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t11_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t11_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t11_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t11_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t12_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t12_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t12_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t12_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t12_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t12_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t13_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t13_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t13_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t13_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t13_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t13_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t14_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t14_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t14_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t14_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t14_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t14_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t15_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t15_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t15_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t16_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t16_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t16_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t16_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t16_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t16_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t17_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t17_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t17_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t17_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t17_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t17_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t18_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t18_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t18_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t18_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t18_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t18_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t1_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t1_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t1_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t1_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t1_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t1_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t2_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t2_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t2_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t2_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t2_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t2_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t35_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t35_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t35_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t35_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t35_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t35_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t36_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t36_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t36_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t36_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t36_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t36_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t37_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t37_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t37_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t37_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t37_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t37_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t38_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t38_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t38_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t38_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t38_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t38_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t39_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t39_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t39_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t39_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t39_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t39_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t3_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t3_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t3_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t3_f4 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-26.88) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250720 (|objective_diff|=1,505,855.25)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 947,010.04
  Actual scenario: 2,452,865.29
  Difference: +1,505,855.25 (+159.0%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C15_ramp_up_BW01_t34
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C15_ramp_up_BW01_t35
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C15_ramp_up_BW02_t34
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C15_ramp_up_BW02_t35
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C15_ramp_up_BW03_t34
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
    Maximum change: 1.00, mean change: 0.06
    Dominant constraint: unknown (contribution 0.0%)

  accept_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_as:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 240.00, mean change: 57.55
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 240.00, mean change: 5.76
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 1.05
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
    Maximum change: 240.00, mean change: 57.55
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 240.00, mean change: 57.55
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 6775.05, mean change: 1641.61
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 1.86
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.16
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 2822 suggestions

  🟢 [LOW] C15_ramp_up_BW01_t34 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t34 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t34 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t34 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t34 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t34 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t34 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t34 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t17 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t39 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t39 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t46 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t46 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t17 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t39 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t39 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t17 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t39 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t39 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t17 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t39 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t39 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t20_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t20_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t20_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t20_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t20_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t20_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t21_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t21_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t21_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t21_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t21_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t22_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t22_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t22_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t22_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t23_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t23_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t23_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t23_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t23_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t23_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t24_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t24_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t25_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t25_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t25_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t25_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t26_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t26_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t26_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t26_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t26_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t26_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t27_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t27_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t27_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t27_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t28_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t28_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t28_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t28_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t28_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t28_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t29_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t29_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t29_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t29_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t30_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t30_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t30_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t30_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t30_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t31_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t31_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t31_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t31_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t31_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t31_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t31_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t31_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t31_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t31_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t31_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t31_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t20_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t20_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t20_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t20_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t20_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t20_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t23_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t23_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t23_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t23_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t24_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t24_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t27_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t27_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t27_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t27_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t27_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t27_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t28_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t28_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t28_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t28_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t28_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t28_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t29_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t29_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t29_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t29_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t29_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t29_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t30_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t30_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t30_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t30_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t30_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t30_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t30_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t30_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t30_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t30_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t31_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t31_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t31_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t31_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t31_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t31_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t31_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t31_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t31_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t31_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t31_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t31_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t20_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t20_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t20_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t20_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t20_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t20_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t20_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t20_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t20_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t20_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t30_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t30_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t30_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t30_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t30_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t30_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t30_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t30_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t30_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t30_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t31_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t31_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t31_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t31_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t31_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t31_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t31_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t31_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t31_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t31_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t31_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t31_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t0_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t0_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t0_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t0_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t0_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t0_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t10_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t10_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t10_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t10_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t10_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t10_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t11_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t11_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t11_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t11_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t11_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t11_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t12_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t12_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t12_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t12_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t12_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t12_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t14_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t14_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t14_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t14_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t14_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t14_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t15_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t15_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t15_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t36_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t36_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t36_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t36_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t36_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t36_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t37_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t37_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t37_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t37_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t37_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t37_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t38_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t38_f2 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-28.65) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250713 (|objective_diff|=1,353,171.15)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 139,721.39
  Actual scenario: 1,492,892.54
  Difference: +1,353,171.15 (+968.5%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C11_load_mono_BW01_p2
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C11_load_mono_BW01_p5
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C11_load_mono_BW02_p2
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C11_load_mono_BW02_p5
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C11_load_mono_BW03_p2
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

[Decision Change Attribution]

  p_load:
    Maximum change: 38.54, mean change: 3.85
    Dominant constraint: unknown (contribution 0.0%)

  p_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  p_AS:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  delta_load:
    Maximum change: 1.00, mean change: 0.10
    Dominant constraint: unknown (contribution 0.0%)

  delta_off:
    Maximum change: 1.00, mean change: 0.10
    Dominant constraint: unknown (contribution 0.0%)

  accept_load:
    Maximum change: 1.00, mean change: 0.09
    Dominant constraint: unknown (contribution 0.0%)

  accept_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_as:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 286.00, mean change: 101.21
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 286.00, mean change: 10.12
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 1.18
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
    Maximum change: 286.00, mean change: 101.21
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 286.00, mean change: 101.21
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 8276.50, mean change: 2842.68
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 1.95
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.06
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 2895 suggestions

  🟢 [LOW] C11_load_mono_BW01_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW01_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW01_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW01_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW02_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW02_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW02_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW02_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW03_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW03_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW03_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW03_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW04_p2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW04_p2 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW04_p5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW04_p5 moderately to leave buffer against forecast error

  🟢 [LOW] C11b_load_zero_BW01_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11b_load_zero_BW01_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C11b_load_zero_BW02_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11b_load_zero_BW02_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C11b_load_zero_BW03_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11b_load_zero_BW03_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C11b_load_zero_BW04_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11b_load_zero_BW04_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C13_load_floor_BW01_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_load_floor_BW01_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_load_floor_BW02_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_load_floor_BW02_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_load_floor_BW03_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_load_floor_BW03_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C13_load_floor_BW04_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C13_load_floor_BW04_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t14 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t14 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t36 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t36 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t36 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t36 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t36 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t36 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t36 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t36 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t3 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t11 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t11 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t11 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t11 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t11 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t11 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t17_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t17_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t17_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t17_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t17_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t17_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t31_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t31_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t31_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t31_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t31_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t31_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t32_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t32_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t32_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t32_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t32_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t32_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t17_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t17_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t17_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t17_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t17_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t17_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t17_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t17_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t17_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t17_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t17_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t17_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t19_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t19_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t19_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t19_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t19_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t19_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t31_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t31_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t31_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t31_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t31_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t31_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t31_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t31_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t31_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t31_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t31_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t31_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t32_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t32_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t32_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t32_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t32_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t32_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t32_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t32_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t32_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t32_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t32_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t32_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t17_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t17_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t17_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t17_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t17_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t17_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t17_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t17_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t17_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t17_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t17_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t17_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t19_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t19_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t19_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t19_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t19_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t19_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t19_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t19_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t19_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t19_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t19_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t19_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t31_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t31_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t31_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t31_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t31_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t31_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t31_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t31_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t31_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t31_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t31_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t31_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t32_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t32_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t32_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t32_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t32_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t32_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t32_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t32_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t32_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t32_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW04_t32_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW04_t32_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t17_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t17_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t17_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t17_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t17_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t17_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t18_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t18_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t18_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t18_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t18_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t18_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t19_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t19_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t19_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t19_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t19_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t19_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t20_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t20_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t20_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t20_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t20_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t20_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t21_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t21_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t21_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t21_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t21_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t22_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t22_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t22_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t22_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t22_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t22_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t23_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t23_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t23_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t23_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t23_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t23_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t24_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t24_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t25_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t25_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t25_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t25_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t26_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t26_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t26_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t26_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t26_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t26_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t27_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t27_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t27_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t27_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t27_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t27_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t28_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t28_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t28_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t28_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t28_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t28_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t29_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t29_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t29_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t29_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t29_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t29_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t30_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t30_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t30_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t30_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t30_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t30_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t31_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t31_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t31_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t31_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t31_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t31_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t32_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t32_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t32_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t32_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t32_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t32_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t36_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t36_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t36_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t36_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t37_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t37_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t37_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t37_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t37_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t37_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t38_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t38_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t38_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t38_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t38_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t38_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t39_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t39_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t39_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t39_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t39_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t39_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t41_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t41_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t41_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t41_f4 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-32.01) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250703 (|objective_diff|=1,342,828.60)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 7,864,662.39
  Actual scenario: 6,521,833.79
  Difference: -1,342,828.60 (-17.1%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C22a_en_lb_BW02_t24_f2
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C22a_en_lb_BW02_t24_f4
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C22a_en_lb_BW02_t24_f6
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C22a_en_lb_BW03_t24_f2
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C22a_en_lb_BW03_t24_f4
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
    Maximum change: 1.00, mean change: 0.03
    Dominant constraint: unknown (contribution 0.0%)

  accept_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_as:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 57.00, mean change: 3.20
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 57.00, mean change: 0.32
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 0.02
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
    Maximum change: 57.00, mean change: 3.20
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 57.00, mean change: 3.20
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 2028.04, mean change: 92.97
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 0.17
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.07
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 528 suggestions

  🟢 [LOW] C22a_en_lb_BW02_t24_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t24_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t24_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t24_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t17_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t17_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t17_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t17_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t17_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t17_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t18_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t18_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t18_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t18_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW01_t18_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW01_t18_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t17_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t17_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t17_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t17_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW02_t17_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW02_t17_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t17_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t17_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t17_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t17_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW03_t17_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW03_t17_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t17_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t17_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t17_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t17_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22b_en_ub_BW04_t17_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22b_en_ub_BW04_t17_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t17_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t17_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t18_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t18_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t18_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t18_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t18_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t18_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t23_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t23_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW01_t24_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW01_t24_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t17_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t17_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t17_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t17_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t17_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t17_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW02_t24_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW02_t24_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t17_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t17_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t17_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t17_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t17_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t17_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW03_t24_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW03_t24_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t0_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t0_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t0_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t0_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t0_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t0_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t10_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t10_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t10_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t10_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t10_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t10_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t11_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t11_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t11_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t11_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t11_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t11_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t12_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t12_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t12_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t12_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t12_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t12_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t13_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t13_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t13_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t13_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t13_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t13_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t14_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t14_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t14_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t14_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t14_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t14_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t15_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t15_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t15_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t15_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t15_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t15_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t16_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t16_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t16_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t16_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t16_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t16_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t17_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t17_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t17_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t17_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t17_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t17_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t1_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t1_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t1_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t1_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t1_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t1_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t23_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t23_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t23_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t23_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t23_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t23_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t24_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t24_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t25_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t25_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t25_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t25_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t26_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t26_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t26_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t26_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t26_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t26_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t27_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t27_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t27_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t27_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t27_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t27_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t28_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t28_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t28_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t28_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t28_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t28_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t29_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t29_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t29_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t29_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t29_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t29_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t2_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t2_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t2_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t2_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t2_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t2_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t30_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t30_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t34_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t34_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t34_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t34_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t34_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t34_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t35_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t35_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t35_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t35_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t35_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t35_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t36_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t36_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t36_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t36_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t36_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t36_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t37_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t37_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t37_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t37_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t37_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t37_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t38_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t38_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t38_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t38_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t38_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t38_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t39_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t39_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t39_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t39_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t39_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t39_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t3_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t3_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t3_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t3_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t3_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t3_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t40_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t40_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t40_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t40_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t40_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t40_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t41_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t41_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t41_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t41_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t41_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t41_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t42_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t42_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t42_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t42_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t42_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t42_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t43_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t43_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t43_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t43_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t43_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t43_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t44_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t44_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t44_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t44_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t44_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t44_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t45_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t45_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t45_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t45_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t45_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t45_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t46_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t46_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t46_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t46_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t46_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t46_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t47_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t47_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t47_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t47_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t47_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t47_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t4_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t4_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t4_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t4_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t4_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t4_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t5_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t5_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t5_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t5_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t5_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t5_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t6_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t6_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t6_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t6_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t6_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t6_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t7_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t7_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t7_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t7_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t7_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t7_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t8_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t8_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t8_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t8_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22c_AS_z_BW04_t8_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22c_AS_z_BW04_t8_f6 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (+19.89) and is the main trigger of constraint sensitivity

------------------------------------------------------------
Detailed Attribution Report for Period 20250709 (|objective_diff|=1,321,699.03)
------------------------------------------------------------

[Objective Comparison]
  Predicted scenario: 1,115,960.45
  Actual scenario: 2,437,659.48
  Difference: +1,321,699.03 (+118.4%)

[Constraint Sensitivity Ranking (Top 5)]

  [1] C11_load_mono_BW01_p3
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [2] C11_load_mono_BW01_p6
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [3] C11_load_mono_BW02_p3
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [4] C11_load_mono_BW02_p6
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

  [5] C11_load_mono_BW03_p3
      Sensitivity score: 0.360 | Priority: LOW
      Dual change: max=0.00, mean=0.00
      Active-set change: +1 intervals
      Additional binding intervals in predicted scenario: [0]
      Diagnosis: The forecast scenario is binding for 1 more intervals than the actual scenario; Additional binding intervals: [0]; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only

[Decision Change Attribution]

  p_load:
    Maximum change: 38.54, mean change: 3.85
    Dominant constraint: unknown (contribution 0.0%)

  p_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  p_AS:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  delta_load:
    Maximum change: 1.00, mean change: 0.10
    Dominant constraint: unknown (contribution 0.0%)

  delta_off:
    Maximum change: 1.00, mean change: 0.10
    Dominant constraint: unknown (contribution 0.0%)

  accept_load:
    Maximum change: 1.00, mean change: 0.21
    Dominant constraint: unknown (contribution 0.0%)

  accept_off:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  accept_as:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  Q_self:
    Maximum change: 386.00, mean change: 118.31
    Dominant constraint: unknown (contribution 0.0%)

  q_load:
    Maximum change: 0.00, mean change: 0.00
    Dominant constraint: unknown (contribution 0.0%)

  q_off:
    Maximum change: 386.00, mean change: 11.83
    Dominant constraint: unknown (contribution 0.0%)

  q_AS:
    Maximum change: 20.00, mean change: 1.18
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
    Maximum change: 386.00, mean change: 118.31
    Dominant constraint: unknown (contribution 0.0%)

  Q_E_t:
    Maximum change: 386.00, mean change: 118.31
    Dominant constraint: unknown (contribution 0.0%)

  var_cost_t:
    Maximum change: 9734.34, mean change: 3058.53
    Dominant constraint: unknown (contribution 0.0%)

  Q_AS_tf:
    Maximum change: 20.00, mean change: 1.89
    Dominant constraint: unknown (contribution 0.0%)

  z_tf:
    Maximum change: 1.00, mean change: 0.12
    Dominant constraint: unknown (contribution 0.0%)

[Improvement Suggestions]
  Showing top 150 of 3501 suggestions

  🟢 [LOW] C11_load_mono_BW01_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW01_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW01_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW01_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW02_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW02_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW02_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW02_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW03_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW03_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW03_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW03_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW04_p3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW04_p3 moderately to leave buffer against forecast error

  🟢 [LOW] C11_load_mono_BW04_p6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C11_load_mono_BW04_p6 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t10 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t10 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t12 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t12 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t33 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t33 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t34 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t34 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW01_t6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW01_t6 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t10 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t10 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t12 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t12 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t33 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t33 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t34 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t34 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW02_t6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW02_t6 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t10 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t10 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t12 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t12 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t33 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t33 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t34 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t34 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW03_t6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW03_t6 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t10 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t10 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t12 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t12 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t33 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t33 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t34 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t34 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t35 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t35 moderately to leave buffer against forecast error

  🟢 [LOW] C15_ramp_up_BW04_t6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C15_ramp_up_BW04_t6 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t11 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t11 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t17 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW01_t5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW01_t5 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t17 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW02_t5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW02_t5 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t17 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW03_t5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW03_t5 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t17 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t17 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t18 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t18 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t19 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t19 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t20 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t20 moderately to leave buffer against forecast error

  🟢 [LOW] C16_ramp_dn_BW04_t5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C16_ramp_dn_BW04_t5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t21_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t21_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t21_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t21_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t21_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t22_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t22_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t22_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t22_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t22_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t22_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t22_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t22_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t23_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t23_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t23_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t23_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t23_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t23_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t24_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t24_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t24_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t24_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t25_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t25_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t25_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t25_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t26_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t26_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t26_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t26_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t26_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t26_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t27_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t27_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t27_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t27_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t27_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t27_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t28_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t28_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t28_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t28_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t28_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t28_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t28_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t28_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t28_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t28_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t28_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t28_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t29_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t29_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t29_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t29_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t29_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t29_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t29_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t29_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t29_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t29_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t29_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t29_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t30_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t30_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t30_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t30_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t30_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t30_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t30_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t31_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t31_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t31_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t31_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t31_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t31_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t31_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t31_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t31_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t31_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW02_t31_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW02_t31_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t21_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t21_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t22_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t22_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t23_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t23_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t23_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t23_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t23_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t23_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t23_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t23_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t23_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t23_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t23_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t23_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t24_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t24_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t24_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t24_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t24_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t24_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t24_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t24_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t24_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t24_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t24_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t24_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t25_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t25_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t26_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t26_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t27_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t27_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t27_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t27_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t27_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t27_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t28_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t28_f2 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t28_f3 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t28_f3 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t28_f4 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t28_f4 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t28_f5 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t28_f5 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t28_f6 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t28_f6 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t28_f7 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t28_f7 moderately to leave buffer against forecast error

  🟢 [LOW] C22a_en_lb_BW03_t29_f2 (sensitivity=0.360)
    Evidence: The forecast scenario is additionally binding for 1 intervals (intervals [0]), indicating that forecast error triggered the constraint too early
    -> [Relax] Relax the boundary of C22a_en_lb_BW03_t29_f2 moderately to leave buffer against forecast error

[Overall Diagnosis]
  P_E_hat has the largest systematic bias (-30.65) and is the main trigger of constraint sensitivity

[Top 150 Constraint Attribution Report Across Remaining Periods]
  Aggregated from 25 remaining periods; showing top 150 of 65252 constraints by average sensitivity.

  [1] C22a_en_lb_BW02_t31_f6
    Average sensitivity: 0.312 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=71121264.643, slack_mean_ratio=71121264.643
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [2] C22a_en_lb_BW03_t31_f6
    Average sensitivity: 0.312 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=71121264.643, slack_mean_ratio=71121264.643
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [3] C22a_en_lb_BW04_t31_f6
    Average sensitivity: 0.312 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=71121264.629, slack_mean_ratio=71121264.629
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [4] C22a_en_lb_BW02_t31_f2
    Average sensitivity: 0.300 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=71121931.176, slack_mean_ratio=71121931.176
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [5] C22a_en_lb_BW02_t31_f4
    Average sensitivity: 0.300 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=71121931.176, slack_mean_ratio=71121931.176
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [6] C22a_en_lb_BW03_t31_f2
    Average sensitivity: 0.300 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=71121931.176, slack_mean_ratio=71121931.176
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [7] C22a_en_lb_BW03_t31_f4
    Average sensitivity: 0.300 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=71121931.176, slack_mean_ratio=71121931.176
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [8] C22a_en_lb_BW04_t31_f2
    Average sensitivity: 0.300 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=71121931.163, slack_mean_ratio=71121931.163
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [9] C22a_en_lb_BW04_t31_f4
    Average sensitivity: 0.300 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=71121931.163, slack_mean_ratio=71121931.163
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [10] C4a_self_lb_BW02_t31
    Average sensitivity: 0.290 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.440, slack_max_ratio=71120002.075, slack_mean_ratio=71120002.075
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [11] C4a_self_lb_BW03_t31
    Average sensitivity: 0.290 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.440, slack_max_ratio=71120002.075, slack_mean_ratio=71120002.075
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [12] C4a_self_lb_BW04_t31
    Average sensitivity: 0.290 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.440, slack_max_ratio=71120002.061, slack_mean_ratio=71120002.061
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [13] C22a_en_lb_BW01_t31_f6
    Average sensitivity: 0.288 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1654.723, slack_mean_ratio=1654.723
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [14] C6a_QE_lb_BW02_t31
    Average sensitivity: 0.288 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=71120002.091, slack_mean_ratio=71120002.091
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [15] C6a_QE_lb_BW03_t31
    Average sensitivity: 0.288 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=71120002.091, slack_mean_ratio=71120002.091
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [16] C6a_QE_lb_BW04_t31
    Average sensitivity: 0.288 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=71120002.078, slack_mean_ratio=71120002.078
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [17] C13_load_floor_BW01_p7
    Average sensitivity: 0.283 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.360, slack_max_ratio=1641092.070, slack_mean_ratio=1641092.070
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [18] C13_load_floor_BW02_p7
    Average sensitivity: 0.283 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.360, slack_max_ratio=1651462.941, slack_mean_ratio=1651462.941
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [19] C13_load_floor_BW03_p7
    Average sensitivity: 0.283 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.360, slack_max_ratio=1651462.941, slack_mean_ratio=1651462.941
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [20] C13_load_floor_BW04_p7
    Average sensitivity: 0.283 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.360, slack_max_ratio=1651462.941, slack_mean_ratio=1651462.941
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [21] C25_lower_coopt_BW02_t31
    Average sensitivity: 0.282 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.480, slack_max_ratio=80640001.950, slack_mean_ratio=80640001.950
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [22] C25_lower_coopt_BW03_t31
    Average sensitivity: 0.282 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.480, slack_max_ratio=80640001.950, slack_mean_ratio=80640001.950
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [23] C25_lower_coopt_BW04_t31
    Average sensitivity: 0.282 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.480, slack_max_ratio=80440001.950, slack_mean_ratio=80440001.950
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [24] C3c_load_price_clear_BW01_t32_p8
    Average sensitivity: 0.281 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.160, slack_max_ratio=2194630.528, slack_mean_ratio=2194630.528
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [25] C3c_load_price_clear_BW01_t32_p9
    Average sensitivity: 0.281 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.160, slack_max_ratio=2194630.528, slack_mean_ratio=2194630.528
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [26] C3c_load_price_clear_BW02_t32_p8
    Average sensitivity: 0.281 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.160, slack_max_ratio=2194630.528, slack_mean_ratio=2194630.528
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [27] C3c_load_price_clear_BW02_t32_p9
    Average sensitivity: 0.281 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.160, slack_max_ratio=2194630.528, slack_mean_ratio=2194630.528
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [28] C3c_load_price_clear_BW03_t32_p8
    Average sensitivity: 0.281 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.160, slack_max_ratio=2194630.528, slack_mean_ratio=2194630.528
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [29] C3c_load_price_clear_BW03_t32_p9
    Average sensitivity: 0.281 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.160, slack_max_ratio=2194630.528, slack_mean_ratio=2194630.528
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [30] C3c_load_price_clear_BW04_t32_p8
    Average sensitivity: 0.281 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.160, slack_max_ratio=2194630.528, slack_mean_ratio=2194630.528
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [31] C3c_load_price_clear_BW04_t32_p9
    Average sensitivity: 0.281 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.160, slack_max_ratio=2194630.528, slack_mean_ratio=2194630.528
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [32] C3c_load_price_clear_BW01_t32_p7
    Average sensitivity: 0.281 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.160, slack_max_ratio=2194630.339, slack_mean_ratio=2194630.339
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [33] C3c_load_price_clear_BW02_t32_p7
    Average sensitivity: 0.281 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.160, slack_max_ratio=2194630.325, slack_mean_ratio=2194630.325
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [34] C3c_load_price_clear_BW03_t32_p7
    Average sensitivity: 0.281 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.160, slack_max_ratio=2194630.325, slack_mean_ratio=2194630.325
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [35] C3c_load_price_clear_BW04_t32_p7
    Average sensitivity: 0.281 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.160, slack_max_ratio=2194630.325, slack_mean_ratio=2194630.325
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [36] C3c_load_price_clear_BW01_t32_p0
    Average sensitivity: 0.280 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.925, slack_mean_ratio=1.925
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [37] C3c_load_price_clear_BW01_t32_p1
    Average sensitivity: 0.280 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.925, slack_mean_ratio=1.925
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [38] C3c_load_price_clear_BW01_t32_p2
    Average sensitivity: 0.280 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.925, slack_mean_ratio=1.925
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [39] C3c_load_price_clear_BW02_t32_p0
    Average sensitivity: 0.280 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.925, slack_mean_ratio=1.925
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [40] C3c_load_price_clear_BW02_t32_p1
    Average sensitivity: 0.280 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.925, slack_mean_ratio=1.925
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [41] C3c_load_price_clear_BW02_t32_p2
    Average sensitivity: 0.280 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.925, slack_mean_ratio=1.925
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [42] C3c_load_price_clear_BW03_t32_p0
    Average sensitivity: 0.280 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.925, slack_mean_ratio=1.925
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [43] C3c_load_price_clear_BW03_t32_p1
    Average sensitivity: 0.280 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.925, slack_mean_ratio=1.925
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [44] C3c_load_price_clear_BW03_t32_p2
    Average sensitivity: 0.280 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.925, slack_mean_ratio=1.925
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [45] C3c_load_price_clear_BW04_t32_p0
    Average sensitivity: 0.280 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.925, slack_mean_ratio=1.925
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [46] C3c_load_price_clear_BW04_t32_p1
    Average sensitivity: 0.280 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.925, slack_mean_ratio=1.925
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [47] C3c_load_price_clear_BW04_t32_p2
    Average sensitivity: 0.280 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.925, slack_mean_ratio=1.925
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [48] C22a_en_lb_BW02_t30_f2
    Average sensitivity: 0.278 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.440, slack_max_ratio=40084882787.624, slack_mean_ratio=40084882787.624
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [49] C22a_en_lb_BW02_t30_f4
    Average sensitivity: 0.278 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.440, slack_max_ratio=40084882787.624, slack_mean_ratio=40084882787.624
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [50] C22a_en_lb_BW02_t30_f6
    Average sensitivity: 0.278 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.440, slack_max_ratio=84881644.766, slack_mean_ratio=84881644.766
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [51] C22a_en_lb_BW03_t30_f2
    Average sensitivity: 0.278 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.440, slack_max_ratio=40084882787.624, slack_mean_ratio=40084882787.624
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [52] C22a_en_lb_BW03_t30_f4
    Average sensitivity: 0.278 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.440, slack_max_ratio=40084882787.624, slack_mean_ratio=40084882787.624
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [53] C22a_en_lb_BW03_t30_f6
    Average sensitivity: 0.278 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.440, slack_max_ratio=84881644.766, slack_mean_ratio=84881644.766
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [54] C22a_en_lb_BW04_t30_f2
    Average sensitivity: 0.278 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.440, slack_max_ratio=40084682788.355, slack_mean_ratio=40084682788.355
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [55] C22a_en_lb_BW04_t30_f4
    Average sensitivity: 0.278 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.440, slack_max_ratio=40084682788.355, slack_mean_ratio=40084682788.355
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [56] C22a_en_lb_BW04_t30_f6
    Average sensitivity: 0.278 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.440, slack_max_ratio=84681645.498, slack_mean_ratio=84681645.498
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [57] C22a_en_lb_BW04_t30_f5
    Average sensitivity: 0.278 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=40058040003.169, slack_mean_ratio=40058040003.169
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [58] C22a_en_lb_BW04_t30_f7
    Average sensitivity: 0.278 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=40058040003.169, slack_mean_ratio=40058040003.169
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [59] C22a_en_lb_BW04_t30_f3
    Average sensitivity: 0.278 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.400, slack_max_ratio=40058040002.660, slack_mean_ratio=40058040002.660
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [60] C22a_en_lb_BW04_t31_f3
    Average sensitivity: 0.278 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.240, slack_max_ratio=46600002.238, slack_mean_ratio=46600002.238
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [61] C22a_en_lb_BW04_t31_f5
    Average sensitivity: 0.278 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.240, slack_max_ratio=46600002.238, slack_mean_ratio=46600002.238
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [62] C22a_en_lb_BW04_t31_f7
    Average sensitivity: 0.278 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.240, slack_max_ratio=46600002.238, slack_mean_ratio=46600002.238
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [63] C22b_en_ub_BW02_t31_f3
    Average sensitivity: 0.276 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.240, slack_max_ratio=0.873, slack_mean_ratio=0.873
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [64] C22b_en_ub_BW02_t31_f5
    Average sensitivity: 0.276 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.240, slack_max_ratio=0.873, slack_mean_ratio=0.873
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [65] C22a_en_lb_BW02_t32_f6
    Average sensitivity: 0.276 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.120, slack_max_ratio=24360854.551, slack_mean_ratio=24360854.551
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [66] C22a_en_lb_BW03_t32_f6
    Average sensitivity: 0.276 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.120, slack_max_ratio=24360854.551, slack_mean_ratio=24360854.551
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [67] C22a_en_lb_BW04_t32_f6
    Average sensitivity: 0.276 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.120, slack_max_ratio=24360854.062, slack_mean_ratio=24360854.062
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [68] C25_lower_coopt_BW02_t32
    Average sensitivity: 0.275 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.240, slack_max_ratio=51560001.197, slack_mean_ratio=51560001.197
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [69] C25_lower_coopt_BW03_t32
    Average sensitivity: 0.275 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.240, slack_max_ratio=51560001.197, slack_mean_ratio=51560001.197
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [70] C25_lower_coopt_BW04_t32
    Average sensitivity: 0.275 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.240, slack_max_ratio=51560001.194, slack_mean_ratio=51560001.194
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [71] C22a_en_lb_BW03_t27_f3
    Average sensitivity: 0.275 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.360, slack_max_ratio=120042760000.931, slack_mean_ratio=120042760000.931
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [72] C22a_en_lb_BW03_t27_f5
    Average sensitivity: 0.275 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.360, slack_max_ratio=120042760000.931, slack_mean_ratio=120042760000.931
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [73] C22a_en_lb_BW03_t27_f7
    Average sensitivity: 0.275 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.360, slack_max_ratio=120042760000.931, slack_mean_ratio=120042760000.931
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [74] C3c_load_price_clear_BW01_t32_p6
    Average sensitivity: 0.275 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.080, slack_max_ratio=2438321.487, slack_mean_ratio=2438321.487
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [75] C3c_load_price_clear_BW02_t32_p6
    Average sensitivity: 0.274 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.080, slack_max_ratio=2441777.832, slack_mean_ratio=2441777.832
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [76] C3c_load_price_clear_BW03_t32_p6
    Average sensitivity: 0.274 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.080, slack_max_ratio=2441777.832, slack_mean_ratio=2441777.832
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [77] C3c_load_price_clear_BW04_t32_p6
    Average sensitivity: 0.274 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.080, slack_max_ratio=2441777.832, slack_mean_ratio=2441777.832
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [78] C3c_load_price_clear_BW01_t33_p3
    Average sensitivity: 0.272 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=12146.458, slack_mean_ratio=12146.458
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [79] C3c_load_price_clear_BW02_t33_p3
    Average sensitivity: 0.272 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=12146.451, slack_mean_ratio=12146.451
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [80] C3c_load_price_clear_BW03_t33_p3
    Average sensitivity: 0.272 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=12146.451, slack_mean_ratio=12146.451
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [81] C3c_load_price_clear_BW04_t33_p3
    Average sensitivity: 0.272 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=12146.451, slack_mean_ratio=12146.451
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [82] C22a_en_lb_BW03_t28_f7
    Average sensitivity: 0.272 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.320, slack_max_ratio=120028520001.696, slack_mean_ratio=120028520001.696
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [83] C3c_load_price_clear_BW02_t33_p8
    Average sensitivity: 0.271 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.120, slack_max_ratio=5776698.297, slack_mean_ratio=5776698.297
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [84] C3c_load_price_clear_BW02_t33_p9
    Average sensitivity: 0.271 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.120, slack_max_ratio=5776698.297, slack_mean_ratio=5776698.297
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [85] C3c_load_price_clear_BW03_t33_p8
    Average sensitivity: 0.271 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.120, slack_max_ratio=5776698.297, slack_mean_ratio=5776698.297
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [86] C3c_load_price_clear_BW03_t33_p9
    Average sensitivity: 0.271 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.120, slack_max_ratio=5776698.297, slack_mean_ratio=5776698.297
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [87] C3c_load_price_clear_BW04_t33_p8
    Average sensitivity: 0.271 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.120, slack_max_ratio=5776698.297, slack_mean_ratio=5776698.297
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [88] C3c_load_price_clear_BW04_t33_p9
    Average sensitivity: 0.271 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.120, slack_max_ratio=5776698.297, slack_mean_ratio=5776698.297
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [89] C3c_load_price_clear_BW01_t33_p8
    Average sensitivity: 0.271 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.120, slack_max_ratio=5776698.279, slack_mean_ratio=5776698.279
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [90] C3c_load_price_clear_BW01_t33_p9
    Average sensitivity: 0.271 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.120, slack_max_ratio=5776698.279, slack_mean_ratio=5776698.279
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [91] C22a_en_lb_BW02_t32_f4
    Average sensitivity: 0.271 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.120, slack_max_ratio=24361210.105, slack_mean_ratio=24361210.105
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [92] C22a_en_lb_BW03_t32_f4
    Average sensitivity: 0.271 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.120, slack_max_ratio=24361210.105, slack_mean_ratio=24361210.105
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [93] C22a_en_lb_BW04_t32_f4
    Average sensitivity: 0.271 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.120, slack_max_ratio=24361209.616, slack_mean_ratio=24361209.616
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [94] C22b_en_ub_BW02_t31_f7
    Average sensitivity: 0.271 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.240, slack_max_ratio=0.854, slack_mean_ratio=0.854
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [95] C3c_load_price_clear_BW02_t33_p7
    Average sensitivity: 0.269 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.080, slack_max_ratio=4422520.970, slack_mean_ratio=4422520.970
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [96] C3c_load_price_clear_BW03_t33_p7
    Average sensitivity: 0.269 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.080, slack_max_ratio=4422520.970, slack_mean_ratio=4422520.970
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [97] C3c_load_price_clear_BW04_t33_p7
    Average sensitivity: 0.269 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.080, slack_max_ratio=4422520.970, slack_mean_ratio=4422520.970
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [98] C3c_load_price_clear_BW01_t33_p7
    Average sensitivity: 0.269 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.080, slack_max_ratio=4422527.375, slack_mean_ratio=4422527.375
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [99] C22a_en_lb_BW01_t32_f6
    Average sensitivity: 0.269 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=922.404, slack_mean_ratio=922.404
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [100] C3c_load_price_clear_BW01_t33_p0
    Average sensitivity: 0.269 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=2.459, slack_mean_ratio=2.459
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [101] C3c_load_price_clear_BW01_t33_p1
    Average sensitivity: 0.269 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=2.459, slack_mean_ratio=2.459
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [102] C3c_load_price_clear_BW01_t33_p2
    Average sensitivity: 0.269 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=2.459, slack_mean_ratio=2.459
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [103] C3c_load_price_clear_BW02_t33_p0
    Average sensitivity: 0.269 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=2.459, slack_mean_ratio=2.459
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [104] C3c_load_price_clear_BW02_t33_p1
    Average sensitivity: 0.269 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=2.459, slack_mean_ratio=2.459
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [105] C3c_load_price_clear_BW02_t33_p2
    Average sensitivity: 0.269 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=2.459, slack_mean_ratio=2.459
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [106] C3c_load_price_clear_BW03_t33_p0
    Average sensitivity: 0.269 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=2.459, slack_mean_ratio=2.459
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [107] C3c_load_price_clear_BW03_t33_p1
    Average sensitivity: 0.269 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=2.459, slack_mean_ratio=2.459
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [108] C3c_load_price_clear_BW03_t33_p2
    Average sensitivity: 0.269 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=2.459, slack_mean_ratio=2.459
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [109] C3c_load_price_clear_BW04_t33_p0
    Average sensitivity: 0.269 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=2.459, slack_mean_ratio=2.459
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [110] C3c_load_price_clear_BW04_t33_p1
    Average sensitivity: 0.269 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=2.459, slack_mean_ratio=2.459
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [111] C3c_load_price_clear_BW04_t33_p2
    Average sensitivity: 0.269 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=2.459, slack_mean_ratio=2.459
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [112] C22a_en_lb_BW03_t31_f7
    Average sensitivity: 0.268 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.080, slack_max_ratio=11000002.411, slack_mean_ratio=11000002.411
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [113] C22a_en_lb_BW03_t31_f3
    Average sensitivity: 0.268 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.080, slack_max_ratio=11000001.745, slack_mean_ratio=11000001.745
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [114] C22a_en_lb_BW03_t31_f5
    Average sensitivity: 0.268 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.080, slack_max_ratio=11000001.745, slack_mean_ratio=11000001.745
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [115] C3c_load_price_clear_BW01_t11_p7
    Average sensitivity: 0.268 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.120, slack_max_ratio=2845362.186, slack_mean_ratio=2845362.186
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [116] C3c_load_price_clear_BW02_t11_p7
    Average sensitivity: 0.268 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.120, slack_max_ratio=2852274.943, slack_mean_ratio=2852274.943
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [117] C3c_load_price_clear_BW03_t11_p7
    Average sensitivity: 0.268 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.120, slack_max_ratio=2852274.943, slack_mean_ratio=2852274.943
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [118] C3c_load_price_clear_BW04_t11_p7
    Average sensitivity: 0.268 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.120, slack_max_ratio=2852274.943, slack_mean_ratio=2852274.943
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [119] C3d_off_price_clear_BW01_t32_p6
    Average sensitivity: 0.268 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.157, slack_mean_ratio=1.157
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [120] C3d_off_price_clear_BW01_t32_p7
    Average sensitivity: 0.268 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.157, slack_mean_ratio=1.157
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [121] C3d_off_price_clear_BW01_t32_p8
    Average sensitivity: 0.268 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.157, slack_mean_ratio=1.157
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [122] C3d_off_price_clear_BW01_t32_p9
    Average sensitivity: 0.268 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.157, slack_mean_ratio=1.157
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [123] C3d_off_price_clear_BW02_t32_p6
    Average sensitivity: 0.268 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.157, slack_mean_ratio=1.157
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [124] C3d_off_price_clear_BW02_t32_p7
    Average sensitivity: 0.268 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.157, slack_mean_ratio=1.157
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [125] C3d_off_price_clear_BW02_t32_p8
    Average sensitivity: 0.268 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.157, slack_mean_ratio=1.157
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [126] C3d_off_price_clear_BW02_t32_p9
    Average sensitivity: 0.268 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.157, slack_mean_ratio=1.157
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [127] C3d_off_price_clear_BW03_t32_p6
    Average sensitivity: 0.268 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.157, slack_mean_ratio=1.157
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [128] C3d_off_price_clear_BW03_t32_p7
    Average sensitivity: 0.268 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.157, slack_mean_ratio=1.157
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [129] C3d_off_price_clear_BW03_t32_p8
    Average sensitivity: 0.268 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.157, slack_mean_ratio=1.157
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [130] C3d_off_price_clear_BW03_t32_p9
    Average sensitivity: 0.268 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.157, slack_mean_ratio=1.157
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [131] C3d_off_price_clear_BW04_t32_p6
    Average sensitivity: 0.268 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.157, slack_mean_ratio=1.157
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [132] C3d_off_price_clear_BW04_t32_p7
    Average sensitivity: 0.268 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.157, slack_mean_ratio=1.157
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [133] C3d_off_price_clear_BW04_t32_p8
    Average sensitivity: 0.268 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.157, slack_mean_ratio=1.157
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [134] C3d_off_price_clear_BW04_t32_p9
    Average sensitivity: 0.268 | Max sensitivity: 0.300 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.000, slack_max_ratio=1.157, slack_mean_ratio=1.157
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [135] C24_raise_coopt_BW01_t33
    Average sensitivity: 0.267 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.560, slack_max_ratio=0.779, slack_mean_ratio=0.779
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [136] C24_raise_coopt_BW02_t33
    Average sensitivity: 0.267 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.560, slack_max_ratio=0.778, slack_mean_ratio=0.778
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [137] C24_raise_coopt_BW03_t33
    Average sensitivity: 0.267 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.560, slack_max_ratio=0.778, slack_mean_ratio=0.778
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [138] C24_raise_coopt_BW04_t33
    Average sensitivity: 0.267 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.560, slack_max_ratio=0.778, slack_mean_ratio=0.778
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: The actual scenario is binding for 1 more intervals than the forecast scenario; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: Forecast error masked the need for this constraint; consider adding a safety margin
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [139] C22b_en_ub_BW03_t30_f3
    Average sensitivity: 0.266 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.200, slack_max_ratio=78.478, slack_mean_ratio=78.478
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [140] C22b_en_ub_BW03_t30_f5
    Average sensitivity: 0.266 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.200, slack_max_ratio=78.478, slack_mean_ratio=78.478
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [141] C22b_en_ub_BW03_t30_f7
    Average sensitivity: 0.266 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.200, slack_max_ratio=78.478, slack_mean_ratio=78.478
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [142] C3c_load_price_clear_BW01_t33_p6
    Average sensitivity: 0.266 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.040, slack_max_ratio=2360546.176, slack_mean_ratio=2360546.176
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [143] C3c_load_price_clear_BW02_t33_p6
    Average sensitivity: 0.266 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.040, slack_max_ratio=2360534.328, slack_mean_ratio=2360534.328
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [144] C3c_load_price_clear_BW03_t33_p6
    Average sensitivity: 0.266 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.040, slack_max_ratio=2360534.328, slack_mean_ratio=2360534.328
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [145] C3c_load_price_clear_BW04_t33_p6
    Average sensitivity: 0.266 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.040, slack_max_ratio=2360534.328, slack_mean_ratio=2360534.328
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [146] C15_ramp_up_BW02_t31
    Average sensitivity: 0.266 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.600, slack_max_ratio=21480000.629, slack_mean_ratio=21480000.629
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [147] C15_ramp_up_BW03_t31
    Average sensitivity: 0.266 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.600, slack_max_ratio=21480000.629, slack_mean_ratio=21480000.629
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [148] C15_ramp_up_BW04_t31
    Average sensitivity: 0.266 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.600, slack_max_ratio=21520000.644, slack_mean_ratio=21520000.644
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [149] C3c_load_price_clear_BW02_t11_p8
    Average sensitivity: 0.265 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.120, slack_max_ratio=2178684.567, slack_mean_ratio=2178684.567
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

  [150] C3c_load_price_clear_BW02_t11_p9
    Average sensitivity: 0.265 | Max sensitivity: 0.360 | Dominant priority: HIGH
    Covered periods: 25 | Average |objective_diff|: 629,321.83
    Average changes: dual_max=0.000, dual_mean=0.000, binding=0.120, slack_max_ratio=2178684.567, slack_mean_ratio=2178684.567
    Priority counts: HIGH=0, MEDIUM=0, LOW=25
    Representative diagnosis: Low sensitivity; Dual multipliers unavailable after LP fixing; sensitivity is estimated from active-set and slack changes only
    Representative recommendation: No recommendation at this stage
    Sample periods: ['20250708', '20250712', '20250724', '20250705', '20250725']

============================================================
