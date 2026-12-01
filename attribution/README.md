# Attribution-guided strategy adaptation

Start with the repository-root [reproduction guide](../REPRODUCING.md).
[RUNNING_EXPERIMENTS.md](../RUNNING_EXPERIMENTS.md) gives numerical replay and
external API commands; [PAPER_RESULTS.md](../PAPER_RESULTS.md) maps each paper
experiment to code, inputs and saved outputs.

## Code

- `code/llm`: original external API clients and pipelines; `generate_proposal.py`
  submits a new policy for a controller-prepared case.
- `code/strategies`: original market/participant models, settlement and notebooks.
- `code/experiments`: scenario builders, numerical controllers, saved-policy
  replay and audits, grouped by market and participant.
- `code/scenario_generation`: links to current scenario entries and historical
  preprocessing utilities.

Dedicated publication-figure drawing scripts are outside the current public
distribution. Original strategy notebooks and scenario-review utilities remain
in their respective code folders.

## Results

The complete archive is grouped by ANEM, PJM and SHANXI, then participant.
Adaptive branches retain their own `with_attribution` / `without_attribution`
records; multi-scenario cases use `001`–`050`, weekly and daily directories.

Paper figures and plotted data are supplied in the archive, including
`results/paper_figures/overall_profit_four_cases_v1`,
`results/SHANXI/retailer/figures` and `results/scenario_figures`.
These paths become available after extraction; the files are excluded from Git.

| Case | Layout and paper selection |
|---|---|
| ANEM thermal/storage | Per-asset fixed, selected rolling, adaptive, Optimal and reference inputs; cross-asset summaries in `results/ANEM/shared` |
| Shanxi retailer | `lookback_3d`, `lookback_7d`, `lookback_14d`; shared baseline/reference results; the paper uses 354 common days |
| PJM storage + PV | `lookback_7d/agent_seven_day_v1`; final five-method summaries in `rolling_completion_v1/summary` |
| Shanxi thermal | Supplementary experiments, outside the main four-case table |
| Legacy strategies | Historical runs; the ANEM storage monthly records are still required for the paper's real-world comparison |

[STRATEGY_RUNS.csv](results/STRATEGY_RUNS.csv) indexes runs/code;
[STRATEGY_CASES.csv.gz](results/STRATEGY_CASES.csv.gz) indexes individual cases.
A submitted candidate can fail acceptance: use `deployed_strategy` and its
settlement to reproduce profit, rather than assuming every proposal was deployed.

Current ANEM rolling entries are `code/experiments/ANEM/thermal/rolling_stochastic`
and `code/experiments/ANEM/storage/rolling_stochastic`. Only the paper's thermal
calibrated and storage uncalibrated comparators have current public entries.
Calibrated storage reference inputs remain necessary for adaptive fallback.
Frozen archive names are retained for path compatibility.
