# Running numerical replays and new experiments

Complete the checkout, environment and archive setup in
[REPRODUCING.md](REPRODUCING.md) first. Commands here run numerical work when
executed by the reader. Saved-policy replay keeps historical policies fixed;
external API generation creates new policies. No single command is claimed to
regenerate all four cases from fresh model calls and recover identical results.

All commands use Bash from the repository root. Use a new output directory for
each independent run. Download the matching archive from
[DATA_DOWNLOAD.md](DATA_DOWNLOAD.md).

## 1. Numerical environment

```bash
source .venv/bin/activate
python -m pip install -r requirements-solver.txt 'openpyxl>=3.1,<4'
unset APEN_EXPERIMENT_OUTPUT
mkdir -p outputs/replay
ANEM=attribution/code/experiments/ANEM
SX=attribution/code/experiments/SHANXI/retailer/shanxi_retailor_50
PJM=attribution/code/experiments/PJM/storage_pv/pjm_storage_pv_50
```

`openpyxl` is needed by the ANEM storage input builder, which also reads the
shared unit-registration workbook; its range is declared in the optional requirements.
Keep these variables in the same shell. Use Python 3.11.8 and Gurobi 12.0.1
with your own valid license. Numerical entries compare objective, settlement,
feasibility and acceptance using explicit tolerances. Different environments
may select alternative optimal solutions; matching rounded paper profits alone
does not replace the entries' numerical checks.

## 2. ANEM fixed, rolling and Optimal benchmarks

Evaluation: 365 days, 2025-02-01 through 2026-01-31. Execute each sequence in
order, keeping the same output within that sequence:

```bash
python "$ANEM/shared/australia_fixed/run.py" prepare --output outputs/replay/anem_fixed
python "$ANEM/shared/australia_fixed/run.py" run --output outputs/replay/anem_fixed --workers 2
python "$ANEM/shared/australia_fixed/run.py" audit --output outputs/replay/anem_fixed
python "$ANEM/shared/australia_fixed/run.py" summarize --output outputs/replay/anem_fixed

python "$ANEM/thermal/rolling_stochastic/run.py" prepare --output outputs/replay/anem_thermal_rolling
python "$ANEM/thermal/rolling_stochastic/run.py" run --output outputs/replay/anem_thermal_rolling --workers 2
python "$ANEM/thermal/rolling_stochastic/run.py" summarize --output outputs/replay/anem_thermal_rolling
python "$ANEM/thermal/rolling_stochastic/validate_models.py" --run-dir outputs/replay/anem_thermal_rolling
python "$ANEM/thermal/rolling_stochastic/audit.py" --run-dir outputs/replay/anem_thermal_rolling

python "$ANEM/storage/rolling_stochastic/run.py" prepare --output outputs/replay/anem_storage_rolling
python "$ANEM/storage/rolling_stochastic/run.py" run --output outputs/replay/anem_storage_rolling --workers 2
python "$ANEM/storage/rolling_stochastic/run.py" summarize --output outputs/replay/anem_storage_rolling
python "$ANEM/storage/rolling_stochastic/audit.py" --run-dir outputs/replay/anem_storage_rolling

python "$ANEM/shared/australia_optimal/run.py" prepare --output outputs/replay/anem_optimal
python "$ANEM/shared/australia_optimal/run.py" run --output outputs/replay/anem_optimal --workers 2
python "$ANEM/shared/australia_optimal/run.py" audit --output outputs/replay/anem_optimal
python "$ANEM/shared/australia_optimal/run.py" summarize --output outputs/replay/anem_optimal
```

Fixed and Optimal each solve both assets. Thermal rolling selects historical
calibration strength (archive `australia_rolling_v2`); storage rolling uses seven
equally weighted prior-day residuals (`australia_rolling_v1`). Each rolling
entry solves only its named asset. Audits include additional cold solves.

Inputs are archived aligned arrays, parameters and reference paths listed in
[PAPER_RESULTS.md](PAPER_RESULTS.md). Each new run retains daily decisions,
settlement, models and completion records; consult its `daily_profit.csv`,
`profit_summary.csv` and audit outputs where provided. Expected rolling totals:
thermal AUD **1,403,184,559.889528**, storage AUD **7,005,931.636272135**.

The Optimal runner solves only the perfect-information policies; other methods
in its comparison columns come from archives. Its historical storage `fixed`
column is not the main paper's Baseline. Use the separate fixed run for that
value, rather than treating every Optimal comparison column as newly solved.

## 3. ANEM deployed adaptive policies

One-day replay of both assets and both branches, followed by an optional full
365-day replay in a separate output directory:

```bash
python "$ANEM/shared/australia_adaptive/replay.py" \
  --start 2025-02-01 --end 2025-02-01 --workers 2 \
  --output outputs/replay/anem_adaptive_sample
python "$ANEM/shared/australia_adaptive/replay.py" \
  --workers 2 --output outputs/replay/anem_adaptive_full
```

Full replay writes 1,460 asset/branch/day records and `replay_summary.json`.
It solves each saved `accepted_strategy.py` and checks daily profit against
saved settlement with a 0.001 AUD tolerance. It replays deployment, not proposal
generation or every historical acceptance gate. Retain calibrated storage
`reference_baseline/australia_adaptive_v1` inputs/decisions: they are required
adaptive initialization/fallback dependencies, distinct from the paper comparator.

## 4. Shanxi retailer: seven-day window

These modes use all 50 saved scenarios, the original settlement model and saved
policies. Statistics re-settles decisions without optimizing; sample/full also
solve historical gates, deployments and fixed/rolling baselines:

```bash
python "$SX/reproduce_saved_experiment.py" --mode statistics \
  --output outputs/replay/shanxi_7d_statistics
python "$SX/reproduce_saved_experiment.py" --mode sample --workers 2 \
  --output outputs/replay/shanxi_7d_sample
python "$SX/reproduce_saved_experiment.py" --mode full --workers 2 \
  --output outputs/replay/shanxi_7d_full
```

The modes are independent. Default sample mode covers 11 scenario-week pairs;
add `--case 17:30`, for example, to select a specific sample and use a new output.
Full mode covers 2,600 scenario-week pairs / 5,200 branch updates. Every mode
re-settles 72,200 saved method-days over the full **361-day** archive.

Check `preflight.json`, `statistics_reproduction.json` and `completion.json`.
Sample/full also produce `replay_case_summary.csv` and `replays/NNN/week_WW/`.
Full mode writes `fresh_gurobi_*` statistical CSVs and is the only mode with
`completion.json.full_fresh_optimization` true. Failure produces `failure.json`
and an unsuccessful exit.

For the **paper**, restrict daily data to 2024-07-21 through 2025-07-09 before
aggregation. After statistics mode, print the common-period means/intervals:

```bash
python - <<'PY'
import pandas as pd
from scipy.stats import t
daily = pd.read_csv('outputs/replay/shanxi_7d_statistics/resettled_daily.csv')
daily = daily[daily['date'].between('2024-07-21', '2025-07-09')]
assert daily.groupby(['method', 'scenario_id']).size().eq(354).all()
totals = daily.groupby(['method', 'scenario_id'])['profit'].sum()
for method, values in totals.groupby(level='method'):
    assert len(values) == 50
    mean = values.mean()
    half = t.ppf(0.975, 49) * values.std(ddof=1) / (50 ** 0.5)
    print(method, f'{mean/1e6:.3f}', f'[{(mean-half)/1e6:.3f}, {(mean+half)/1e6:.3f}]')
PY
```

For full replay, concatenate `replays/*/week_*/four_method_daily.csv` instead
of reading `resettled_daily.csv` to aggregate newly optimized decisions. Apply
the same date restriction. Baseline, rolling, non-attribution and attribution
means should round to **15.203, 19.455, 30.013, 31.250** CNY million. Optimal is
a separate reference listed in [PAPER_RESULTS.md](PAPER_RESULTS.md).

## 5. Shanxi retailer: three- and fourteen-day windows

Inspect the selections first (no solves or result writes; numerical modules
must still be importable), then replay a sample or the full selection:

```bash
python "$SX/replay_three_day_saved.py" --inspect
python "$SX/replay_fourteen_day_saved.py" --inspect

python "$SX/replay_three_day_saved.py" --execute --scenarios 17 --weeks 1 \
  --output outputs/replay/shanxi_3d_sample
python "$SX/replay_fourteen_day_saved.py" --execute --scenarios 17 --weeks 1 \
  --output outputs/replay/shanxi_14d_sample

python "$SX/replay_three_day_saved.py" --execute \
  --output outputs/replay/shanxi_3d_full
python "$SX/replay_fourteen_day_saved.py" --execute \
  --output outputs/replay/shanxi_14d_full
```

Full defaults cover 50 scenarios × 51 weeks × two branches: 5,100 cases per
window. Read `replay_completion.json` and per-case `replay_complete.json` for
coverage and maximum differences. These entries check numerical agreement and
deliberately suppress profit output; they do not create replacement paper
tables. Use the archived window summaries listed in REPRODUCING.md for the table.

## 6. PJM storage + PV: saved records and sampled replay

The supplied audits perform record checks and sampled cold solves; there is no
full saved-policy replay CLI equivalent to Shanxi's `--mode full`. Run these in
the working extraction, as they write derived reports into the saved run:

```bash
unset APEN_EXPERIMENT_OUTPUT
python "$PJM/audit_completed.py"
python "$PJM/audit_rolling_completion.py"
python "$PJM/summarize_five_methods.py"
```

The first audit checks adaptive distributions, feasibility and cash records,
including 18 sampled cold solves. The second checks all 6,950 scored rolling
days and nine sampled solves. Reports are `final_audit.json` and
`rolling_completion_v1/rolling_audit.json` below
`attribution/results/PJM/storage_pv/lookback_7d/agent_seven_day_v1/`.
`audit_completed.py --skip-replay` skips its cold solves but still checks records
and writes a report; it is not static verification.

The summarizer reads saved results and writes `rolling_completion_v1/summary`
without solving. The common period is 139 days, 2025-06-15 through 2025-10-31.
A passed sampled audit or rebuilt summary does not establish that all 21,900
adaptive gate/deployment days have been optimized again.

## 7. New external API experiments

This creates **new** policies and outcomes. Keep the saved scenarios for a
comparable setup; choose new output directories rather than archived cases.

```bash
python -m pip install -r requirements-llm.txt
mkdir -p outputs/new_runs
export ATTRIBUTION_API_KEY="your-provider-key"
export ATTRIBUTION_BASE_URL="https://your-provider.example/v1"
export ATTRIBUTION_MODEL="your-provider-model-id"
```

Replace placeholders with provider settings. The original OpenAI-compatible
`StrategyAdvisor` client also accepts `OPENAI_API_KEY` / `OPENAI_BASE_URL`.
`.env.example` is not automatically loaded. `generate_proposal.py` caches one
completion as `api_completion.json` and submits one policy for each prepared
case. Failed submission does not trigger another outcome-selected candidate.
Only `with_attribution` receives attribution diagnostics; permissions/budgets
are otherwise shared. See [PROPOSAL_API.md](attribution/code/llm/PROPOSAL_API.md).

### ANEM: 53 weeks, two assets, two branches

```bash
export APEN_EXPERIMENT_OUTPUT="$PWD/outputs/new_runs/anem"
python "$ANEM/shared/australia_adaptive/engine.py" init
(
  set -e
  for week in $(seq 1 53); do
    week_id=$(printf '%02d' "$week")
    python "$ANEM/shared/australia_adaptive/engine.py" prepare --week "$week"
    for branch in without_attribution with_attribution; do
      python attribution/code/llm/generate_proposal.py --experiment anem-thermal \
        --case-directory "$APEN_EXPERIMENT_OUTPUT/thermal/$branch/week_$week_id"
      python attribution/code/llm/generate_proposal.py --experiment anem-storage \
        --case-directory "$APEN_EXPERIMENT_OUTPUT/battery/$branch/week_$week_id"
    done
    python "$ANEM/shared/australia_adaptive/engine.py" freeze --week "$week"
    python "$ANEM/shared/australia_adaptive/engine.py" evaluate --week "$week"
  done
)
```

Freeze/evaluate follows all four submissions. Preparation includes numerical
diagnostics; evaluation solves the gate and deployments. Initialization reuses
archived aligned inputs and calibrated fallback decisions. This is a new
adaptive experiment with those dependencies, not new baseline generation.

### PJM: 20 weeks, 50 scenarios, two branches

```bash
export APEN_EXPERIMENT_OUTPUT="$PWD/outputs/new_runs/pjm"
python "$PJM/run_experiment.py" init
python "$PJM/run_experiment.py" baseline --methods fixed,rolling --workers 2
python "$PJM/run_experiment.py" groundtruth --workers 2
(
  set -e
  for week in $(seq 1 20); do
    week_id=$(printf '%02d' "$week")
    for branch in without_attribution with_attribution; do
      python "$PJM/run_experiment.py" prepare --branch "$branch" --week "$week" --workers 2
      for scenario in $(seq 1 50); do
        scenario_id=$(printf '%03d' "$scenario")
        python attribution/code/llm/generate_proposal.py --experiment pjm-storage-pv \
          --case-directory "$APEN_EXPERIMENT_OUTPUT/$branch/$scenario_id/week_$week_id"
      done
    done
    python "$PJM/run_experiment.py" freeze --week "$week"
    python "$PJM/run_experiment.py" evaluate --week "$week" --workers 2
  done
  python "$PJM/summarize.py"
)
```

The 100 proposals precede validation each week. Here both baseline methods are
already complete, so `summarize.py` writes all four forecast-driven methods to
`summary/profit_summary.csv`, and the perfect-information total to
`summary/result_payload.json` under `groundtruth.profit_usd` (daily values are
in `summary/groundtruth_daily.csv`). Do not then run `summarize_five_methods.py`:
that historical completion entry expects an earlier summary without rolling
and would reject an already complete four-method daily table. Historical
rolling-completion audits also require their original inventory/run-state files.

### Shanxi retailer: three- or fourteen-day window

Choose one window per run. For fourteen days, set `window=fourteen`,
`selector=shanxi-retailer-14d`, and a new `shanxi_14d` output. That controller
computes its fixed-policy warmup automatically before preparation.

```bash
window=three
selector=shanxi-retailer-3d
export APEN_EXPERIMENT_OUTPUT="$PWD/outputs/new_runs/shanxi_3d"
controller="$SX/run_${window}_day_policy_experiment.py"
python "$controller" init
(
  set -e
  for week in $(seq 1 51); do
    week_id=$(printf '%02d' "$week")
    python "$controller" prepare --week "$week" --workers 2
    for branch in without_attribution with_attribution; do
      for scenario in $(seq 1 50); do
        scenario_id=$(printf '%03d' "$scenario")
        python attribution/code/llm/generate_proposal.py --experiment "$selector" \
          --case-directory "$APEN_EXPERIMENT_OUTPUT/$branch/$scenario_id/week_$week_id"
      done
    done
    python "$controller" evaluate --week "$week" --workers 2
  done
)
```

The controllers enforce the all-100-proposal barrier in `evaluate`; they have
no `freeze` action. They retain saved fixed/rolling reference inputs. Inspect
new acceptance, completion and deployment files. Historical reporting/audit
scripts requiring the archived source inventories are not generic reporters
for newly generated experiments.

### Shanxi retailer: seven-day continuation

Initialization copies the recorded first three weeks. This is a continuation
from a fixed prefix, not independent first-week regeneration. From week 4,
prepare/submit **without_attribution first**, then **with_attribution**, before
evaluating all 100 proposals:

```bash
export APEN_EXPERIMENT_OUTPUT="$PWD/outputs/new_runs/shanxi_7d"
python "$SX/run_full_policy_replay.py" init
(
  set -e
  for week in $(seq 4 52); do
    week_id=$(printf '%02d' "$week")
    for branch in without_attribution with_attribution; do
      python "$SX/run_full_policy_replay.py" prepare --branch "$branch" --week "$week" --workers 2
      for scenario in $(seq 1 50); do
        scenario_id=$(printf '%03d' "$scenario")
        python attribution/code/llm/generate_proposal.py --experiment shanxi-retailer-7d \
          --case-directory "$APEN_EXPERIMENT_OUTPUT/$branch/$scenario_id/week_$week_id"
      done
    done
    python "$SX/run_full_policy_replay.py" evaluate --week "$week" --workers 2
  done
)
```

For paper-number reconstruction use section 4. The original multistage API
pipeline remains in `$SX/adaptive.py` and `$SX/parallel_adaptive.py`: advice,
strategy refinement, mathematical extraction and code refinement. Its setup is
distinct from this continuation and does not promise the same policy sequence.

Loops stop on failure. Resolve missing inputs, provider errors or invalid
proposals before continuing; do not skip cases to compute a profit table.
Finish each week before preparing the next. New API outputs carry their own
response/submission metadata. The historical saved results do not establish
that these new API calls have been run or produced those policies.

## 8. Optional scenario regeneration

Saved scenarios are authoritative for paper replay. Generate separate copies
from the saved parameters/seeds without changing those inputs:

```bash
unset APEN_EXPERIMENT_OUTPUT
python "$SX/scenarios.py" --run outputs/scenarios/shanxi \
  --reference data/scenarios/SHANXI/retailer/reference.json --namespace formal --count 50
python "$PJM/scenarios.py" --out outputs/scenarios/pjm
python "$PJM/review.py" --out outputs/scenarios/pjm
```

Shanxi writes truth, configuration, reference and `scenarios/formal/formal_NNN.npz`.
PJM writes aligned truth, scenarios, metadata and diagnostics; `review.py`
regenerates trajectories for comparison. These commands create data and are
separate from replay. Generating new folders does not automatically switch the
trading controllers away from their published saved inputs.

## 9. Optional fresh rule parsing

Use REPRODUCING.md section 4 to locate the archived saved-label statistics. Fresh parsing
requires `requirements-llm.txt` and exported provider settings from `.env.example`.
Original scripts retain their batch configuration style; there is no shared CLI:

| Stage | Script under `rule_parsing/code/original/` | Configure before running |
|---|---|---|
| Generation and cross-evaluation | `structured_generation_eval.py` | `rule_name`, `chunk_tag`, `time_str`, `output_dir`, model/evaluator lists |
| Refinement | `refine.py` | Rule/chunk, preceding round's inputs and new output directory |
| Evaluate refined output | `refine_eval.py` | Refined input, matching rule/chunk and new output directory |

Work in a separate checkout; set new outputs under `outputs/` and connect each
stage to the preceding batch. Historical default round names are not an
automatic pipeline. Repeat for all documents/rounds as required. Supply new
human labels and coverage matching before computing new HR/recall. Do not swap
fresh outputs into the 39-source paper index while retaining old annotations.

Supplementary Shanxi thermal and historical rule examples are outside the
four-case main result and are not prerequisites for these reproduction steps.
