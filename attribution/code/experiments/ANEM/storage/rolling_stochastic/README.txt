ANEM storage: rolling stochastic strategy

This is the storage method used in the paper's four-case comparison. It uses
the previous seven complete daily error blocks as seven equally weighted
price scenarios. There is no historical calibration-strength selection.
The storage model, boundary conditions, settlement and scenario arithmetic
are unchanged from the saved paper implementation.

Code entry: attribution/code/experiments/ANEM/storage/rolling_stochastic/run.py
Saved daily results: attribution/results/ANEM/storage/rolling_stochastic/australia_rolling_v1
Saved inputs and annual summaries: attribution/results/ANEM/shared/australia_rolling_v1
Evaluation: 2025-02-01 to 2026-01-31, 365 days; saved profit AUD 7,005,931.636272135.
The archive uses the asset key "battery". Original archive names remain in the current paper-selected ZIP for compatibility.

Numerical replay requires Python 3.11, the recorded numerical dependencies,
Gurobi and the downloaded data. Install openpyxl>=3.1,<4 as well: the shared
input builder reads the unit-registration workbook. From the repository root,
choose a NEW output:

python attribution/code/experiments/ANEM/storage/rolling_stochastic/run.py prepare --output outputs/ANEM/storage/rolling_stochastic
python attribution/code/experiments/ANEM/storage/rolling_stochastic/run.py run --output outputs/ANEM/storage/rolling_stochastic
python attribution/code/experiments/ANEM/storage/rolling_stochastic/audit.py --run-dir outputs/ANEM/storage/rolling_stochastic

run.py executes storage only. audit.py checks all 365 storage days and performs
three saved-input solver replays; it is not a static-only command. Its output
includes a storage-only audit. Annual/monthly paper comparisons and figures
are documented in PAPER_RESULTS.md and REPRODUCING.md.

The saved setup retains offline-corrected energy forecasts, actual FCAS
prices treated as known, and independent daily initial states. It is a
retrospective benchmark under those assumptions.

Complete setup and independent replay steps: repository-root
REPRODUCING.md and RUNNING_EXPERIMENTS.md.
