ANEM thermal and storage: weekly attribution comparison

Evaluation: 365 days, 2025-02-01 through 2026-01-31. Each asset/branch has 53
weekly proposals. The first three historical days provide proposal evidence;
the following four form the chronological acceptance gate. Deployment and
calibration use only the information available at each decision date.

Both adaptive branches initialize from the calibrated rolling policy and use
it as their acceptance reference and fallback. Retained inputs and decisions
are under ANEM/{thermal,storage}/reference_baseline/australia_adaptive_v1.
These are necessary replay dependencies, distinct from the paper's rolling
comparison: calibrated thermal rolling and uncalibrated storage rolling.
Acceptance requires total four-day gain above 0.01 AUD and at least three days
with gain no lower than -0.01 AUD. A failed proposal deploys the fixed fallback.

Strategy interface:
build_distribution(forecast, history_forecasts, history_actuals,
                   baseline_scenarios, baseline_alpha)
The output has 1--7 scenarios with 48 half-hour values, normalized nonnegative
weights and permitted planning options. Physical constraints, daily initial
states and independent cash settlement remain unchanged. Planning penalties
do not become real costs. The attribution branch additionally receives exact
four-block Shapley cash diagnostics with residuals/weights/options held fixed.

engine.py manages init, prepare, freeze and evaluate. For new runs set
APEN_EXPERIMENT_OUTPUT to a new absolute directory and generate each prepared
case with attribution/code/llm/generate_proposal.py. See REPRODUCING.md.
replay.py replays saved accepted strategies into a new output directory;
audit.py also includes sampled cold solver replays. These are not static checks.

The archive retains input packets, policies, gates, daily inputs/distributions,
solver models, decisions and settlement. It also retains numerical recovery
records for the week-50 thermal solve; the strengthened bound does not change
physical feasibility, the objective or the acceptance threshold.

Interpretation: forecasts are the original offline-corrected series; actual
FCAS prices are treated as known. The method design followed inspection of
historical annual baselines, and the saved policy generation was not an
independently blinded confirmation. New external API calls do not establish
the provenance of the saved policy realization or guarantee its returns.
