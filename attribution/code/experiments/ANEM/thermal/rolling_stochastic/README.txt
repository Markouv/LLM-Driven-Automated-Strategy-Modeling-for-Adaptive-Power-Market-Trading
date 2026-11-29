ANEM thermal: rolling stochastic strategy

This is the thermal method used in the paper's four-case comparison. Using
the previous seven complete days, it selects a calibration strength from
0, 0.25, 0.5 and 1 by the last four historical days' settled profits. Each
validation day uses only its earlier history. Candidate energy prices are
bounded to [-1000, 20300]; the deterministic minimum-price quotation rule and
the original physical model and settlement are retained.

Code entry: attribution/code/experiments/ANEM/thermal/rolling_stochastic/run.py
Saved daily results: attribution/results/ANEM/thermal/rolling_stochastic/australia_rolling_v2
Saved annual summaries: attribution/results/ANEM/shared/australia_rolling_v2
Shared aligned inputs and unit parameters: attribution/results/ANEM/shared/australia_rolling_v1
Evaluation: 2025-02-01 to 2026-01-31, 365 days; saved profit AUD 1,403,184,559.889528.
Use the current paper-selected ZIP linked in repository-root DATA_DOWNLOAD.md.

Numerical replay requires Python 3.11, the recorded numerical dependencies,
Gurobi and the downloaded archive. From the repository root, choose a NEW output:

python attribution/code/experiments/ANEM/thermal/rolling_stochastic/run.py prepare --output outputs/ANEM/thermal/rolling_stochastic
python attribution/code/experiments/ANEM/thermal/rolling_stochastic/run.py run --output outputs/ANEM/thermal/rolling_stochastic
python attribution/code/experiments/ANEM/thermal/rolling_stochastic/validate_models.py --run-dir outputs/ANEM/thermal/rolling_stochastic
python attribution/code/experiments/ANEM/thermal/rolling_stochastic/audit.py --run-dir outputs/ANEM/thermal/rolling_stochastic

run.py executes thermal only: 365 deployments and 5,840 historical validation
solves. validate_models.py compares six model objectives using the original
formulation frozen in the archive. audit.py checks historical selections and
settlement and performs three cold solver replays. These commands run solvers;
the source-only release checks do not. See PAPER_RESULTS.md for main results.

The method was designed after inspecting the earlier rolling experiment.
Calibration choices use past days, but the saved setup retains offline-corrected
energy forecasts, known actual FCAS and independent daily initial states.
The quotation rule can affect realized clearing; changes relative to earlier
records cannot be attributed solely to calibration-strength selection.

Complete setup and independent replay steps: repository-root
REPRODUCING.md and RUNNING_EXPERIMENTS.md.
