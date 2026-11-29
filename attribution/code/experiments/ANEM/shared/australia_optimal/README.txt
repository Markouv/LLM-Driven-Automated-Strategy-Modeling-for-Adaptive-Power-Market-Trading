ANEM perfect-information references

run.py solves the thermal and storage Optimal policies for 365 independent
days, 2025-02-01 through 2026-01-31, using actual energy and ten FCAS prices.
Physical constraints, settlement and independent daily initial states follow
the retained numerical models. It does not solve the other comparison methods;
those are read from the saved reference results.

From the repository root with requirements-solver.txt and a valid Gurobi license:

python attribution/code/experiments/ANEM/shared/australia_optimal/run.py prepare --output outputs/replay/anem_optimal
python attribution/code/experiments/ANEM/shared/australia_optimal/run.py run --output outputs/replay/anem_optimal --workers 2
python attribution/code/experiments/ANEM/shared/australia_optimal/run.py audit --output outputs/replay/anem_optimal
python attribution/code/experiments/ANEM/shared/australia_optimal/run.py summarize --output outputs/replay/anem_optimal

Use a new output for independent replay. A prepared run can resume; --start and
--end restrict a run batch, while complete audit requires all 730 asset-days.
Preparation retains actual inputs, numerical sources, parameters and reference
profits. Solves and cold replays use the prepared model snapshots.

Daily asset/date outputs include inputs.npz, distribution.json, model.lp,
solver.log, result.json, settlement.json and completed.json. Top-level outputs
include profit_summary.csv, comparison_daily.csv, comparison_monthly.csv,
paired_differences.csv and optimal_solver_bounds.csv. The latter retains solver
bounds/tolerances, rather than asserting exact arithmetic optimality.

Saved results: attribution/results/ANEM/shared/australia_optimal_v1.
Optimal totals: thermal AUD 1,441,557,254.3237388; storage AUD 9,155,679.360701421.
The thermal model retains integer energy, FCAS, commitment, ramping, minimum
on/off times, fuel segments and initial state. The storage reference uses the
retained 50 MW model without an added cyclic end-of-day energy constraint.

The archive's historical storage fixed reference has 212 days with actions
incompatible with that 50 MW model, reaching 100 MW. It is not the main paper's
Baseline and its feasibility cannot be reconstructed from the incomplete older
parameter record. The audit records this separately in comparison_exceptions.json
and selected_battery_compatibility.json; it does not relax feasibility to pass
those records. For the paper's Baseline, use australia_fixed_v1 (AUD 7.261 million),
not this archive's historical fixed reference (AUD 7.154 million).

Version selection followed inspection of earlier results. An annual single
path is not an independent multi-scenario sample. See repository-root
PAPER_RESULTS.md for the final five-method selection and RUNNING_EXPERIMENTS.md
for the replay sequence.
