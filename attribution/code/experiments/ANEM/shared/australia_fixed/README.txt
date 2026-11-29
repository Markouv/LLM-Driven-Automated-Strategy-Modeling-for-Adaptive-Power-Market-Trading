ANEM fixed strategy: both assets

The paper Baseline uses the common physical model with fixed formulation and
parameters. Decisions change with each day's point forecast. There is no
history-error calibration, risk tuning or weekly strategy update. Evaluation
covers 365 independent days, 2025-02-01 through 2026-01-31, with 48 half-hours
per day. Energy forecasts retain the original offline correction; actual FCAS
prices are treated as known for planning.

From the repository root, after installing requirements-solver.txt and a valid
Gurobi license, use a NEW output directory consistently:

python attribution/code/experiments/ANEM/shared/australia_fixed/run.py prepare --output outputs/replay/anem_fixed
python attribution/code/experiments/ANEM/shared/australia_fixed/run.py run --output outputs/replay/anem_fixed --workers 2
python attribution/code/experiments/ANEM/shared/australia_fixed/run.py audit --output outputs/replay/anem_fixed
python attribution/code/experiments/ANEM/shared/australia_fixed/run.py summarize --output outputs/replay/anem_fixed

Inputs: attribution/results/ANEM/shared/australia_adaptive_v1/aligned_inputs.npz
and attribution/results/ANEM/shared/australia_rolling_v1/thermal_unit_params.json.
The implementation uses australia_adaptive/common.py, shared/market_models.py,
shared/market_audit.py and utils/code/anem_support.py. Keep the whole repository
and extracted archive so their portable references resolve.

The run solves 730 asset-days with one solver thread per model and a 1e-4
relative gap. The audit checks inputs, distributions, feasibility and cash,
and includes eight cold solves. Daily inputs, model.lp, result.json,
settlement.json and completed.json are retained under asset/date directories.
Top-level outputs include daily_profit.csv, profit_summary.csv and comparison
summaries. An existing prepared directory can resume with run; independent
reproduction should start with a new output.

Saved paper summaries: attribution/results/ANEM/shared/australia_fixed_v1.
Annual Baseline profits: thermal AUD 1,375,691,344.3660688; storage
AUD 7,261,365.4170834385. Use these 365-day results in the main table, not the
older fixed storage value in australia_optimal_v1 or incomplete earlier thermal
records. One annual path does not supply a 50-scenario confidence interval.

See repository-root REPRODUCING.md, RUNNING_EXPERIMENTS.md and PAPER_RESULTS.md.
