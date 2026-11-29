# Reproducing the current paper

All paths below are relative to this repository. Download and extract the data
archive as described in [DATA_DOWNLOAD.md](DATA_DOWNLOAD.md). The repository may
be cloned under any directory name; no sibling `APEN`, `outputs`,
`GPT-reference-coverage`, `code-public` or local `others` backup is required by
the current paper's documented entries.

## Environment

The numerical experiment record specifies **Python 3.11.8**, NumPy 1.26.4,
pandas 2.3.3, SciPy 1.11.1 and Gurobi 12.0.1. Use Python 3.11 for the recorded environment.

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python utils/code/verify_release.py --with-data
```

Install `requirements-solver.txt` and your own valid Gurobi license for solver
replays. Install `requirements-llm.txt` only for new model calls. Optional
document collection and notebook tools are listed in `requirements-optional.txt`.
The historical record does not contain exact versions of every LLM SDK or
`json-repair`; their declared ranges are compatibility requirements, not a
claim that those exact environments were recorded or newly executed.
`requirements-resolved.txt` additionally records one fully resolved 55-package
optional environment. pip dry-run resolved it on Python 3.11 / macOS arm64;
packages were not installed or executed during release preparation.

## Three distinct operations

1. **Saved-result statistics and figures:** use archived labels, evaluations,
   decisions and table inputs. No new language-model responses are needed.
2. **Numerical replay:** execute saved submitted/deployed strategies against
   saved inputs, with the recorded numerical environment. This invokes Gurobi.
3. **New authoring:** call a language model or supply newly authored proposals.
   This is a new experiment; identical prompts do not guarantee the original
   strategies, annotations or paper numbers.

The release preparation performed static checks only. It did not rerun any
of these experiments, regenerate figures, or test fresh solver/API execution.

## Rule parsing

| Task | Entry / input / output |
|---|---|
| Original generation and cross-evaluation | `rule_parsing/code/original/structured_generation_eval.py` |
| Correction and subsequent evaluation | `rule_parsing/code/original/refine.py`, `refine_eval.py` |
| Rule texts and prompts | `data/rules/`; `rule_parsing/code/prompts/` |
| Exact paper source selection | `rule_parsing/results/paper/PARSING_SOURCES.csv`: 39 human-labelled files and their evaluator directories |
| Fixed recall reference | `rule_parsing/results/coverage/current/`, `coverage/evidence/` |
| Recompute metrics | `rule_parsing/code/paper_analysis/collect_parsing_results.py` |
| Render parsing figures/tables | `rule_parsing/code/paper_analysis/render_parsing_results.py` |
| Saved paper metrics and figures | `rule_parsing/results/paper/{analysis,tables,figures}/` |

The original generation scripts have single-batch defaults. Select the rule
document, batch and round explicitly when doing new generation; they are not
an automatic three-market rerun. For exact published statistics, use the saved
human labels and fixed reference sets (NER 437, PJM 717, Shanxi 437).

## Trading experiments

| Paper case | Code below `attribution/code/experiments/` | Saved input/result selection |
|---|---|---|
| ANEM thermal and storage baseline | `ANEM/shared/australia_fixed/run.py` | `attribution/results/ANEM/shared/australia_fixed_v1` |
| ANEM storage rolling | `ANEM/storage/rolling_stochastic/run.py` | `attribution/results/ANEM/shared/australia_rolling_v1` |
| ANEM thermal rolling | `ANEM/thermal/rolling_stochastic/run.py` | `attribution/results/ANEM/shared/australia_rolling_v2` |
| ANEM with/without attribution | `ANEM/shared/australia_adaptive/engine.py`; frozen replay: `replay.py` | `attribution/results/ANEM/shared/australia_adaptive_v1`, including `aligned_inputs.npz` and accepted strategies |
| ANEM perfect-information reference | `ANEM/shared/australia_optimal/run.py` | `attribution/results/ANEM/shared/australia_optimal_v1` |
| Shanxi retailer, 7 days | `SHANXI/retailer/shanxi_retailor_50/reproduce_saved_experiment.py` | `attribution/results/SHANXI/retailer/lookback_7d/agent_full_period_v4` |
| Shanxi retailer, 3 days | Same code directory: `replay_three_day_saved.py` | `attribution/results/SHANXI/retailer/lookback_3d/agent_three_day_v1` |
| Shanxi retailer, 14 days | Same code directory: `replay_fourteen_day_saved.py` | `attribution/results/SHANXI/retailer/lookback_14d/agent_fourteen_day_v1` |
| PJM storage + PV | `PJM/storage_pv/pjm_storage_pv_50/run_experiment.py`; `record_proposal.py` records externally authored proposals | `data/scenarios/PJM/storage_pv/scenario_review_v1`; `attribution/results/PJM/storage_pv/lookback_7d/agent_seven_day_v1` |

Each ANEM rolling entry runs only its named asset. Thermal uses historical
calibration (the archived `australia_rolling_v2` thermal results); storage uses
uncalibrated seven-day residuals (the archived `australia_rolling_v1` battery
results). Both require an explicit new `--output` for `prepare`, `run` and
`summarize`. See the README beside each runner for numerical replay commands.
The retained inputs and frozen sources keep their archive names. Use the
archive edition identified in DATA_DOWNLOAD.md. Calibrated storage inputs and
decisions retained under `reference_baseline/australia_adaptive_v1` are required
for adaptive initialization and fallback; they are not a second paper comparator.

ANEM uses 365 days, 2025-02-01 through 2026-01-31. Shanxi comparisons use the
common 354 days, 2024-07-21 through 2025-07-09, across 50 forecast scenarios;
the full seven-day archive also contains seven earlier days. PJM uses 139 days,
2025-06-15 through 2025-10-31, across 50 scenarios. Its latest five-method
summary is `rolling_completion_v1/summary`.

The main ANEM storage baseline is `fixed_v1`, not the obsolete baseline total
inside the optimal-reference summary. Shanxi's 354-day seven-day summary is
stored in the three-day folder as `historical_seven_day_same_dates_summary.csv`.
See [PAPER_RESULTS.md](PAPER_RESULTS.md) before aggregating any result.

The seven-day replay accepts `--mode statistics`, `--mode sample`, or
`--mode full`, with a required **new** `--output` directory. Statistics resettle
saved decisions; sample/full modes solve strategies again. The three- and
fourteen-day entries default to inspection and require `--execute --output ...`
for replay; their default selections cover all saved scenarios/weeks/branches.
ANEM's adaptive `replay.py` takes a new `--output` and optional start/end dates.

PJM's `audit_completed.py` and `audit_rolling_completion.py` combine saved-record
checks with **sampled** cold solver replays. They are not full all-day replay
commands and may write audit outputs. `record_proposal.py` does not generate
language-model proposals. The supplied controller, frozen proposals and
recorded outcomes expose the complete experiment, but no single tested command
is claimed to re-author and rerun all four cases from scratch.

Distributed source comparisons use `attribution/results/reproduction_sources`
from the ZIP. They compare retained runtime snapshots with their distributed copies;
personal text metadata may be normalized. These checks do not authenticate
original authorship or imply byte identity to every historical record. Nanosecond filesystem modification times are not used as portable
archive identity checks.
Historical submission/validation ordering uses the original times stored in
`ARCHIVE_TIMESTAMPS.sqlite3`; new output files use their actual filesystem times.

## Figures and the real-world storage table

| Paper result | Code entry |
|---|---|
| Overall profit and paired gains | `attribution/code/figures/overall_profit_four_cases/draw_profit_previews.py` |
| Shanxi scenario 017 strategy process | `attribution/code/figures/shanxi_strategy_process/draw_figure12.py` |
| Shanxi scenario 017, week 30 | `attribution/code/figures/shanxi_week30_case/draw_figure13.py` |
| 3/7/14-day window sensitivity | `attribution/code/figures/window_sensitivity/draw_profit_sensitivity.py` |
| Forecast scenarios | `attribution/code/figures/forecast_scenarios/draw_forecast_scenarios.py` |
| Real-world ANEM storage comparison | Cell 4 (zero-based index 3) of `attribution/code/strategies/ANEM/storage/draw_image.ipynb` |

The storage comparison uses the archived `ANEM/storage/legacy_strategies`
monthly `summary_adjusted.csv` files for 2025-03 through 2026-01. They remain in
the ZIP because they are current paper inputs. Historical helper versions used
by final drawing scripts remain in the source tree.

Figure scripts write to their declared result directories. Work on a separate
extracted copy when regenerating outputs to retain the downloaded originals.
Times New Roman reproduces the intended typography. Set `PAPER_FONT_DIR` to an
installed font directory if necessary; figure scripts fall back to an available
serif font when it is absent. Fonts are not distributed.


## New model calls

Export your provider key, endpoint and model identifier using `.env.example` as
a template. The file is not automatically loaded. New calls use the original
OpenAI-compatible `StrategyAdvisor` client. No personal instructions or
coordination transcripts are part of the generation prompt.

`attribution/code/llm/generate_proposal.py` reads only a prepared case's permitted
historical packet, previous policy/proposal and historical arrays. Only the
attribution branch receives its attribution report. It requests one complete
policy and concise evidence, then invokes the existing submission checks.
The original controllers still freeze proposals and apply their chronological
acceptance and fallback rules. Each API completion is saved once; a failed
submission does not trigger an outcome-based second proposal.

Set `APEN_EXPERIMENT_OUTPUT` to a new absolute directory outside
`attribution/results`. It is read by the current ANEM, PJM and Shanxi controllers.
Prepare historical packets before invoking the API entry. For example:

```bash
export APEN_EXPERIMENT_OUTPUT="$PWD/outputs/new_anem"
export ATTRIBUTION_MODEL="your-provider-model-id"
# Export OPENAI_API_KEY and optionally OPENAI_BASE_URL in your shell.
python attribution/code/experiments/ANEM/shared/australia_adaptive/engine.py init
python attribution/code/experiments/ANEM/shared/australia_adaptive/engine.py prepare --week 1
python attribution/code/llm/generate_proposal.py --experiment anem-thermal \
  --case-directory "$APEN_EXPERIMENT_OUTPUT/thermal/without_attribution/week_01"
```

The example performs new model/solver work when the reader runs it. Submit the
other three ANEM asset/branch cases before `freeze --week 1` and
`evaluate --week 1`; continue chronologically. Each subsequent week uses only
its own settled history.

| API experiment selector | Packet preparation / numerical controller |
|---|---|
| `anem-thermal`, `anem-storage` | `ANEM/shared/australia_adaptive/engine.py` |
| `pjm-storage-pv` | `PJM/storage_pv/pjm_storage_pv_50/run_experiment.py` |
| `shanxi-retailer-3d` | `SHANXI/retailer/shanxi_retailor_50/run_three_day_policy_experiment.py` |
| `shanxi-retailer-7d` | Same directory: `run_full_policy_replay.py` (continuation retains the recorded three-week prefix) |
| `shanxi-retailer-14d` | Same directory: `run_fourteen_day_policy_experiment.py` |
| `shanxi-thermal` | `SHANXI/thermal/shanxi_fire_50/runner.py` (supplementary experiment) |

Controller paths in the table are relative to `attribution/code/experiments`.
Shanxi and PJM case paths are `RUN/BRANCH/NNN/week_WW`. ANEM uses
`RUN/ASSET/BRANCH/week_WW`, with `battery` as the storage asset key.
All cases for both branches must be submitted before the existing validation
barrier; the API entry does not skip or replace that barrier.

The original Shanxi retailer pipeline remains in `adaptive.py` and
`parallel_adaptive.py`: advice, strategy refinement, mathematical extraction,
then code refinement through the original external API clients. It is distinct
from replaying the paper's saved continuation. Original clients for the other
markets remain in `attribution/code/llm`.

Saved policies and numerical outcomes are a fixed historical realization.
API regeneration is a new experiment and is not an exact reconstruction of
how the archived policies were produced. Neither a new API connection nor
unchanged prompts guarantee the same policies or paper results. The saved
comparisons are exploratory, conditional on the supplied market history and
forecast scenarios; they are not independently blinded confirmation. The
ANEM method design followed inspection of historical annual baselines. Window
comparisons also differ in initialization, inheritance and calibration spans.
These limitations remain relevant after reducing the published file set.

The optional Shanxi thermal case and historical rule1/rule2 examples are not
part of the four-case paper result.
