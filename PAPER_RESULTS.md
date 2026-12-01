# Paper experiments, inputs and expected results

Paths are relative to the repository root. Download and extract the current
[complete archive](DATA_DOWNLOAD.md) before following [REPRODUCING.md](REPRODUCING.md).
[RUNNING_EXPERIMENTS.md](RUNNING_EXPERIMENTS.md) contains the numerical and API
commands. Paper labels below identify the current manuscript items independently
of any later figure/table renumbering.

## Rule parsing

The files in this table are supplied in the downloadable ZIP and become
available after extraction. The paper-specific statistics collector and figure
renderer are outside the current public distribution.

| Paper item | Available material | Inputs | Archived output |
|---|---|---|---|
| `tab:parsing_ner`, `tab:parsing_pjm`, `tab:parsing_shanxi` | Saved metrics and tables for inspection | 39 annotated sources/evaluator directories in `rule_parsing/results/paper/PARSING_SOURCES.csv`; fixed coverage evidence | `rule_parsing/results/paper/analysis/parsing_metrics.json`; `rule_parsing/results/paper/tables/parsing_metrics.tex` |
| `fig:parsing_rounds` | Saved figure and underlying metrics | `rule_parsing/results/paper/analysis/parsing_metrics.json` | `rule_parsing/results/paper/figures/parsing_rounds.pdf` |
| `tab:accepted_errors` | Saved vote audit and table | Final-round evaluator responses, without replacing missing votes by inherited labels | `rule_parsing/results/paper/tables/parsing_accepted_errors.tex`; `rule_parsing/results/paper/analysis/final_round_vote_audit.json` |
| `fig:eval_result`, `fig:refine_result` | Saved illustrative assets | Shanxi settlement-rule examples in the three-round archive | `rule_parsing/results/paper/figures/eval_result.pdf`, `refine_result.pdf` |

Rule texts are in `data/rules`; original generation/evaluation/refinement code
is in `rule_parsing/code/original`, prompts in `rule_parsing/code/prompts`.
Round 1 is initial parsing; rounds 2/3 are refinement and cross-evaluation.
Use `rule_parsing/results/coverage/current` and
`coverage/evidence/source_instances.json`: the fixed reference has 437 NER,
717 PJM and 437 Shanxi rule units. Other historical denominators in
`coverage/history` are not inputs to the paper tables. Expected headline
statistics: pooled HR 16.56% to 6.41%; GPT 5.4 HR 3.77% to 1.68%, final recall
80.20%. See REPRODUCING.md for the count-pooling convention.

## Main four-case comparison

Code entries in this table are below `attribution/code/experiments/`.

| Case/method | Entry | Input | Saved result |
|---|---|---|---|
| ANEM fixed, both assets | `ANEM/shared/australia_fixed/run.py` | Adaptive aligned arrays, shared physical/settlement models and thermal unit parameters | `attribution/results/ANEM/shared/australia_fixed_v1`; daily results under each asset's `baseline` |
| ANEM thermal rolling | `ANEM/thermal/rolling_stochastic/run.py` | Aligned arrays and unit parameters in `ANEM/shared/australia_rolling_v1` | `attribution/results/ANEM/thermal/rolling_stochastic/australia_rolling_v2`; summaries in `ANEM/shared/australia_rolling_v2` |
| ANEM storage rolling | `ANEM/storage/rolling_stochastic/run.py` | ANEM market data and archived baseline inputs | `attribution/results/ANEM/storage/rolling_stochastic/australia_rolling_v1`; summaries in `ANEM/shared/australia_rolling_v1` |
| ANEM adaptive, both branches | `ANEM/shared/australia_adaptive/engine.py`; saved deployment replay: `replay.py` | `attribution/results/ANEM/shared/australia_adaptive_v1/aligned_inputs.npz`; saved policies and calibrated reference inputs | Per-asset `with_attribution` / `without_attribution` case trees; shared `australia_adaptive_v1` summaries |
| ANEM Optimal, both assets | `ANEM/shared/australia_optimal/run.py` | Same aligned actual prices; retained physical constraints and daily initial states | `attribution/results/ANEM/shared/australia_optimal_v1`; per-asset `optimal` trees |
| Shanxi retailer, 7 days | `SHANXI/retailer/shanxi_retailor_50/reproduce_saved_experiment.py` | `data/scenarios/SHANXI/retailer`; `attribution/results/SHANXI/retailer/baseline_and_reference`; saved branch policies | `attribution/results/SHANXI/retailer/lookback_7d/agent_full_period_v4` |
| PJM storage + PV | `PJM/storage_pv/pjm_storage_pv_50/run_experiment.py`; audits described in RUNNING_EXPERIMENTS.md | `data/scenarios/PJM/storage_pv/scenario_review_v1`; frozen proposals and original numerical model | `attribution/results/PJM/storage_pv/lookback_7d/agent_seven_day_v1` |

The shared/per-asset ANEM layouts are joined by the portable path catalog; do
not flatten the archive or create substitute copies of missing legacy paths.
Thermal rolling is calibrated; storage rolling is uncalibrated seven-day
residual rolling. Storage calibrated inputs/decisions under
`attribution/results/ANEM/storage/reference_baseline/australia_adaptive_v1`
are adaptive initialization/acceptance/fallback dependencies, not another
standalone paper comparator.

| Case | Paper evaluation | Summary selection |
|---|---|---|
| ANEM thermal/storage | 365 days, 2025-02-01–2026-01-31; one path per asset | `ANEM/shared/australia_fixed_v1/profit_summary.csv` for Baseline; `australia_optimal_v1/profit_summary.csv` for rolling, adaptive and Optimal |
| Shanxi retailer | 354 days, 2024-07-21–2025-07-09; 50 scenarios | `SHANXI/retailer/lookback_3d/agent_three_day_v1/historical_seven_day_same_dates_summary.csv`; Optimal from `groundtruth_gurobi_v1/five_method_profit_summary.csv` in the same directory |
| PJM storage + PV | 139 days, 2025-06-15–2025-10-31; 50 scenarios | `PJM/storage_pv/lookback_7d/agent_seven_day_v1/rolling_completion_v1/summary/profit_summary.csv` |

Summary paths above are below `attribution/results`. The Shanxi seven-day
archive covers 361 days, but the paper uses the 354-day common period. Its
common-period seven-day summary is physically stored alongside the three-day
experiment. ANEM storage Baseline must be **7.261 million**, not the older
**7.154 million** baseline retained inside the Optimal comparison archive.

For `tab:comparison`, expected profits are:

| Method | ANEM thermal (AUD million) | ANEM storage (AUD million) | Shanxi retailer (CNY million) | PJM storage+PV (USD million) |
|---|---:|---:|---:|---:|
| Baseline | 1375.691 | 7.261 | 15.203 | 5.513 |
| Rolling stochastic | 1403.185 | 7.006 | 19.455 | 5.551 |
| Non-attribution adaptive | 1405.872 | 7.159 | 30.013 | 5.606 |
| Attribution-guided adaptive | 1408.316 | 7.317 | 31.250 | 5.873 |
| Optimal | 1441.557 | 9.156 | 36.959 | 10.716 |

Saved figure files and plotted data are available in the ZIP under
`attribution/results/paper_figures/overall_profit_four_cases_v1`.
The archive retains this recorded directory name; the dedicated drawing scripts
and figure files are outside the current Git checkout.
`cumulative_profit_gain.pdf` maps to `fig:overall_profit_gain`;
`paired_attribution_gain.pdf` maps to `fig:paired_attribution_gain`.
`figure_data.json`, `cumulative_gain_data.csv` and `paired_attribution_gain.csv`
retain units, periods and plotted values. Confidence intervals are over 50
complete scenario totals (Student t, 49 degrees of freedom); paired intervals
first subtract within matching scenarios. ANEM has no scenario confidence band.

## Real-world storage comparison

`tab:comparison2` uses code cell 4 (zero-based index 3) of
`attribution/code/strategies/ANEM/storage/draw_image.ipynb`. Its inputs are the
monthly `summary_adjusted.csv` files in
`attribution/results/ANEM/storage/legacy_strategies`, March 2025–January 2026.
The exclusion set is 20250208, 20250513, 20251125, 20251126, 20251218, 20251219
and 20260110; 20250208 is outside the selected months.

The attribution-guided policy uses improve0 in March–May, improve2 in
June–November, and improve3 in December–January. Non-attribution uses
improve1_heuristic, improve2_heuristic and improve3_heuristic in those periods.
Expected AUD totals: Baseline 4,635,748.427; Real-world 4,870,012.450;
Non-attribution 5,041,561.661; Attribution-guided 5,047,401.534;
Optimal 6,773,692.615. See
`attribution/results/ANEM/storage/real_world_table_check.json`.
The separate `analysis/australia_battery_real_comparison_v1` archive does not
replace this paper table or its recorded monthly policy switches.

## Window sensitivity and Shanxi scenario 017

Paths in the following table are below `attribution/results/SHANXI/retailer`.
All sensitivity summaries use the same 354 days and 50 scenarios.

| Window | Code below `attribution/code/experiments/SHANXI/retailer/shanxi_retailor_50/` | Paper summary |
|---|---|---|
| 3 days | `replay_three_day_saved.py` | `lookback_3d/agent_three_day_v1/groundtruth_gurobi_v1/five_method_profit_summary.csv` |
| 7 days | `reproduce_saved_experiment.py` | `lookback_3d/agent_three_day_v1/historical_seven_day_same_dates_summary.csv` |
| 14 days | `replay_fourteen_day_saved.py` | `lookback_14d/agent_fourteen_day_v1/full_period_profit_summary.csv` |

Use `mean_profit`, `ci95_low`, `ci95_high`, selecting the full/common-period
rows. Three-day and fourteen-day saved policies/cases are in their respective
lookback directories; all windows use the saved Shanxi scenario data.

The following figures and supporting data are supplied in the ZIP; their
dedicated drawing scripts are outside the current public distribution.

| Paper item | Archived evidence | Result below `attribution/results/SHANXI/retailer/figures/` |
|---|---|---|
| `tab:lookback_profit`, `fig:lookback_profit` | Common-period window summaries and plotted values | `window_sensitivity_v6/figure_data.json`, `window_profit_sensitivity.pdf` |
| `fig:shanxi_retailer_case` | Scenario 017 process records and supporting CSVs | `shanxi_strategy_process_v6/figure12_strategy_process.pdf`, case CSVs |
| `fig:shanxi_week30_case` | Week 30 diagnostics, validation and deployment records | `shanxi_week30_case_v4/figure13_key_update.pdf`, diagnostics/validation/deployment CSVs |

The example uses both branches of scenario `017` in the seven-day archive;
the detailed case uses `with_attribution/017/week_30`. Expected window means
and instructions for locating the archived figures are in REPRODUCING.md.

## Scenarios, individual policies and supplementary experiments

Current scenario constructors are in the market/participant experiment folders,
with entry links collected under `attribution/code/scenario_generation`.
Inputs/parameters are in `data/{market_data,scenarios,scenario_plans}`.
The saved appendix scenario figure and its plotted data are supplied in the ZIP
under `attribution/results/scenario_figures/forecast_scenarios_v2`.

`attribution/results/STRATEGY_RUNS.csv` lists runs and code entries;
`STRATEGY_CASES.csv.gz` indexes 22,812 archived cases, including historical and
supplementary cases. It is not the count of main-paper adaptive submissions.
The `proposal` is a candidate; `deployed_strategy` is the accepted or fallback
policy that actually produced trades. Consult acceptance/completion records
before associating a proposal with a reported profit.

Shanxi thermal (`attribution/code/experiments/SHANXI/thermal/shanxi_fire_50`,
results under `attribution/results/SHANXI/thermal`), earlier trials and legacy
strategy examples are supplementary. They are not part of the four-case main
table. Retained archived filenames and frozen sources keep their historical
names for compatibility. They do not add extra rolling comparator entries to
the current ANEM main experiment.
