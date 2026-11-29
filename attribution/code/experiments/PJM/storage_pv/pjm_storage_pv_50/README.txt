PJM-labelled storage + PV: inputs, saved results and execution

This case uses NYISO PJM-interface PTID 61847 prices and NASA POWER-estimated PV,
not native PJM nodal prices or measured plant PV. Prices use America/New_York;
PV is joined after UTC-to-local conversion. The evaluation is 2025-06-15 through
2025-10-31 (139 days), with 50 forecast trajectories and two adaptive branches.
Earlier dates supply historical calibration and validation inputs.

Setup and full commands: repository-root REPRODUCING.md and RUNNING_EXPERIMENTS.md.
All commands below start at that root; there is no leading code/ directory.
Use Python 3.11 and the recorded dependencies. Numerical audits require Gurobi
12.0.1 and a valid license; saved summaries need the numerical modules installed.

Saved scenarios: data/scenarios/PJM/storage_pv/scenario_review_v1.
truth.npz and scenarios/formal/formal_NNN.npz are authoritative arrays, with
153 days, 24 hourly day-ahead and 48 half-hour real-time values for price/PV.
Metadata, masks and issue times retain the alignment and scenario assumptions.
Raw inputs: data/market_data/PJM. Parameters: data/scenario_plans/PJM/storage_pv.

Optional scenario regeneration, writing a separate directory:
python attribution/code/experiments/PJM/storage_pv/pjm_storage_pv_50/scenarios.py --out outputs/scenarios/pjm
python attribution/code/experiments/PJM/storage_pv/pjm_storage_pv_50/review.py --out outputs/scenarios/pjm
python attribution/code/experiments/PJM/storage_pv/pjm_storage_pv_50/plot_review.py --out outputs/scenarios/pjm

review.py reconstructs all trajectories for comparison; this is data generation,
not a static check. The plotting step produces diagnostic assets. The optional
Excel workbook is not required for numerical reproduction.

Saved trading run:
attribution/results/PJM/storage_pv/lookback_7d/agent_seven_day_v1

Each branch contains NNN/week_WW packets, proposals, deployed policies, acceptance
records, calibration, daily decisions and settlement. There are 20 weeks,
2,000 adaptive submissions, 8,000 validation days and 13,900 deployment days.
Model and policy sources are retained in source_snapshot/reproduction_sources.
The latest complete five-method summary is rolling_completion_v1/summary.
The earlier summary covers fixed and the adaptive branches, with a separate
common groundtruth reference; it is not the final rolling-inclusive table.

Saved-record summaries and numerical audits (write derived reports in the
working extraction; no new LLM calls):
unset APEN_EXPERIMENT_OUTPUT
python attribution/code/experiments/PJM/storage_pv/pjm_storage_pv_50/audit_completed.py
python attribution/code/experiments/PJM/storage_pv/pjm_storage_pv_50/audit_rolling_completion.py
python attribution/code/experiments/PJM/storage_pv/pjm_storage_pv_50/summarize_five_methods.py

The first audit checks adaptive distributions, physical feasibility and cash,
with 18 sampled cold solves. The rolling audit checks 6,950 rolling days and
nine sampled cold solves. They write final_audit.json and
rolling_completion_v1/rolling_audit.json. They do not re-solve every case/day.
The summarizer writes daily_profit.csv, profit_by_scenario.csv,
profit_summary.csv, paired comparisons and result_payload.json under
rolling_completion_v1/summary without solving.

Expected USD million profits: fixed 5.513, rolling 5.551, non-attribution 5.606,
attribution-guided 5.873, groundtruth 10.716. Confidence intervals use 50 complete
forecast-trajectory totals conditional on the shared actual history. Groundtruth
is one common actual-input optimum, not 50 independent truth paths.

New API experiments use run_experiment.py: init, baseline, groundtruth, then
prepare each branch, submit one proposal per scenario, freeze all 100 proposals,
evaluate, and advance chronologically. Set APEN_EXPERIMENT_OUTPUT to a new
absolute directory. generate_proposal.py supplies external API proposals;
record_proposal.py alone is only a recorder. The complete shell loop and
summary ordering are in RUNNING_EXPERIMENTS.md. Fresh proposals need not match
the saved policies or paper returns.

Scenario calibration uses the original offline reference errors. Subsequent
trading calibration uses only previously completed days. The simulated issue
time is not a real forecast-provider publication log. PV remains meteorologically
estimated; historical price aggregation and zero-irradiance masks retain the
archived conventions. See DATA_SOURCES.md for the source and modeling scope.
