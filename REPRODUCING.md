# Reproducing the paper results

Start here with a clean checkout and the complete data archive. This guide
explains how to inspect archived rule-parsing statistics and rebuild trading
statistics and figures from saved observations and strategies.
[RUNNING_EXPERIMENTS.md](RUNNING_EXPERIMENTS.md) gives the separate commands for
numerical replay, scenario generation and new external API calls.
[PAPER_RESULTS.md](PAPER_RESULTS.md) maps each paper table/figure to its inputs.

**Data download:** use the current **[paper-selected ZIP on Google Drive](https://drive.google.com/file/d/1UqG0pK6K1G56PeZcfuLsOa8QPrN4uVOw/view?usp=drive_link)**.
It matches the current repository layout. See [DATA_DOWNLOAD.md](DATA_DOWNLOAD.md)
for file size and contents; older release archives are separate editions.

## 1. Download the code and prepare Python

Commands use Bash on Linux/macOS, or Bash in WSL on Windows. Run them from the
repository root, beside this file, with no extra `code/` prefix. No sibling
manuscript directory or private backup is required.

```bash
git clone https://github.com/Markouv/LLM-Driven-Automated-Strategy-Modeling-for-Adaptive-Power-Market-Trading.git apen-reproduction
cd apen-reproduction
git rev-parse HEAD
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python utils/code/verify_release.py
```

Record the printed commit identifier with any new outputs. These instructions
target current `main`; v1.0.0 and v1.1.0 are historical snapshots.

The numerical record uses Python **3.11.8**, NumPy **1.26.4**, pandas **2.3.3**,
SciPy **1.11.1** and Gurobi **12.0.1**. Prefer Python 3.11.8 for numerical replay.
`requirements.txt` installs numerical/figure dependencies, excluding Gurobi and
LLM clients. Exact historical `json-repair` and LLM SDK versions were not
recorded; their ranges are compatibility requirements. `requirements-resolved.txt`
is an optional Python 3.11 / macOS arm64 environment, not a cross-platform lockfile.

## 2. Extract the matching archive

Download `APEN_data_and_experiments.zip` from the current-edition link in
[DATA_DOWNLOAD.md](DATA_DOWNLOAD.md). The ZIP is 8,607,277,888 bytes
(8.02 GiB), containing 1,843,264 payload files. Expanded contents and metadata
occupy about 40.56 GiB before filesystem overhead. Allow at least 60 GiB for the
ZIP and working extraction, plus space for new solves. The many small files can
make extraction slow.

Extract **into the repository root**, without an extra enclosing directory:

```bash
python -m zipfile -e /absolute/path/to/APEN_data_and_experiments.zip .
python utils/code/verify_release.py --with-data
```

```text
apen-reproduction/
  README.md
  data/{rules,market_data,scenarios,scenario_plans,...}
  rule_parsing/results/{NER,PJM,SHANXI,coverage,paper,...}
  attribution/results/{ANEM,PJM,SHANXI,paper_figures,reproduction_sources,...}
  ARCHIVE_MANIFEST.json
  ARCHIVE_CONTENTS.csv
  ARCHIVE_TIMESTAMPS.sqlite3
```

The check should finish with `"status": "passed"`, `parsing_sources: 39`, and
`strategy_cases: 22812`. It checks source syntax, portable paths, indexed case
files and distributed numerical source snapshots. It does not optimize, call
models or recompute results. Optional ZIP integrity/inventory checking:

```bash
python utils/code/release_archive.py verify /absolute/path/to/APEN_data_and_experiments.zip
```

Keep the inventory, source snapshots and timestamp database. Historical record
paths are resolved by `utils/code/workspace_paths.py`; the recorded original
absolute root is a compatibility alias, not a directory the reader must create.

## 3. Choose the reproduction level

| Operation | Additional dependencies | What it establishes |
|---|---|---|
| Inspect archived rule-parsing statistics, tables and figures | None | Access the reported metrics, reference evidence and evaluator-vote audit |
| Recompute trading statistics and figures | None beyond `requirements.txt` | Trading paper numbers follow from the selected distributed records |
| Re-settle saved Shanxi decisions | `requirements-solver.txt` because modules import Gurobi; no optimization in this mode | Saved bids reproduce settlement and statistics |
| Replay frozen policies | `requirements-solver.txt`, a valid Gurobi license; `openpyxl` for ANEM storage input preparation | Numerical agreement over the entry's specified scope |
| Generate new proposals | Solver dependencies/license, `requirements-llm.txt`, provider credentials | A new experiment, potentially with different policies and profits |

Use the clean extraction as a **working reproduction copy**. The trading commands
below rewrite derived JSON/CSV/tables/figures in their listed directories. Keep the
ZIP as the reference. Numerical replay writes separate `outputs/` directories.
Clear any override left by a new run before using saved results:

```bash
unset APEN_EXPERIMENT_OUTPUT
```

## 4. Low-hallucination rule parsing

Extract the ZIP to inspect the saved rule-parsing results listed below. These
files are distributed in the archive and are excluded from the Git checkout.
The public code includes original generation/evaluation/refinement scripts and
reference-coverage tools. The paper-specific statistics collector and figure
renderer are outside this distribution, so no automatic command for rebuilding
the parsing tables and figures is provided here.

The saved statistics refer to the 39 human-labelled files/evaluator directories in
`rule_parsing/results/paper/PARSING_SOURCES.csv`, plus fixed-reference evidence
in `rule_parsing/results/coverage/{current,evidence}`.

| Archived file below `rule_parsing/results/paper/` | Paper item |
|---|---|
| `analysis/parsing_metrics.json` | Per-market/model and pooled three-round metrics |
| `analysis/final_round_vote_audit.json` | Final-round acceptance reconstructed from evaluator votes |
| `tables/parsing_metrics.tex` | NER, PJM and Shanxi HR/recall tables |
| `tables/parsing_accepted_errors.tex` | Accepted-incorrect output table |
| `figures/parsing_rounds.pdf`, `.svg`, `.png` | Three-round parsing figure |

Expected checks: pooled hallucination across all models/markets **16.56% → 6.41%**;
GPT 5.4 **3.77% → 1.68%**, with final recall **80.20%**. Reference counts are
NER **437**, PJM **717**, Shanxi **437**. Pool numerators and denominators rather
than averaging percentages. Missing final-round votes remain unresolved where
the recorded responses cannot establish acceptance.

Saved `figures/eval_result.pdf` and `figures/refine_result.pdf` are separate
Shanxi illustrations included in the archive.

## 5. Four-case profit comparison

Recompute daily cumulative gains and paired statistics, check scenario/date
coverage, and export the overall figure:

```bash
python attribution/code/figures/overall_profit_four_cases/draw_profit_previews.py
```

Outputs under `attribution/results/paper_figures/overall_profit_four_cases/`:
`figure_data.json`, `cumulative_gain_data.csv`, `cumulative_profit_gain.pdf`
(the paper's `overall_profit_gain.pdf`), and paired-gain files. The script checks
the paired values, then copies the final paired artwork from the saved
`paper_figures/overall_profit_preview_v1` directory. The full archive is needed
even when final images already exist in Git.

Print the five-method table directly from the selected summaries with this
read-only snippet. It explicitly selects the current ANEM fixed Baseline and
the **354-day** Shanxi period:

```bash
python - <<'PY'
import csv
from pathlib import Path
root = Path('attribution/results')
def rows(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))
methods = ('fixed', 'rolling', 'without_attribution', 'with_attribution', 'optimal')
cases = {}
anem = root / 'ANEM/shared'
fixed = rows(anem / 'australia_fixed_v1/profit_summary.csv')
selected = rows(anem / 'australia_optimal_v1/profit_summary.csv')
for asset in ('thermal', 'battery'):
    values = {r['method']: float(r['profit_aud']) for r in selected if r['asset'] == asset}
    values['fixed'] = next(float(r['profit_aud']) for r in fixed
                           if r['asset'] == asset and r['method'] == 'fixed_profit_aud')
    cases['ANEM ' + asset] = values
sx = root / 'SHANXI/retailer/lookback_3d/agent_three_day_v1'
cases['Shanxi retailer'] = {
    r['method'].replace('rolling_stochastic', 'rolling'): float(r['mean_profit'])
    for r in rows(sx / 'historical_seven_day_same_dates_summary.csv')
}
cases['Shanxi retailer']['optimal'] = next(float(r['mean_profit']) for r in
    rows(sx / 'groundtruth_gurobi_v1/five_method_profit_summary.csv')
    if r['method'] == 'groundtruth')
pjm = root / 'PJM/storage_pv/lookback_7d/agent_seven_day_v1/rolling_completion_v1/summary'
cases['PJM storage+PV'] = {
    ('optimal' if r['method'] == 'groundtruth' else r['method']): float(r['mean_usd'])
    for r in rows(pjm / 'profit_summary.csv')
}
print('Profit in millions of the case currency')
print('method,' + ','.join(cases))
for method in methods:
    print(method + ',' + ','.join(f'{v[method] / 1e6:.3f}' for v in cases.values()))
print('\nOptimality gap (%)')
for method in methods[:-1]:
    print(method + ',' + ','.join(
        f'{100 * (1 - v[method] / v["optimal"]):.2f}' for v in cases.values()))
PY
```

Expected profits (million AUD, AUD, CNY and USD, respectively):

| Method | ANEM thermal | ANEM storage | Shanxi retailer | PJM storage+PV |
|---|---:|---:|---:|---:|
| Baseline | 1375.691 | 7.261 | 15.203 | 5.513 |
| Rolling stochastic | 1403.185 | 7.006 | 19.455 | 5.551 |
| Non-attribution adaptive | 1405.872 | 7.159 | 30.013 | 5.606 |
| Attribution-guided adaptive | 1408.316 | 7.317 | 31.250 | 5.873 |
| Optimal | 1441.557 | 9.156 | 36.959 | 10.716 |

Attribution-guided gaps are **2.31%, 20.08%, 15.45%, 45.19%**. Shanxi/PJM values
are means of complete scenario totals; confidence intervals use 50 scenarios,
not individual days as independent replicates. Paired attribution gains should
be CNY **1.238 million**, 95% CI **[1.000, 1.475]**, positive in **47/50** Shanxi
scenarios; and USD **0.267 million**, CI **[0.171, 0.362]**, positive in **43/50**
PJM scenarios. ANEM has one annual path per asset and no trajectory interval.

## 6. Window sensitivity and Shanxi examples

```bash
python attribution/code/figures/window_sensitivity/draw_profit_sensitivity.py
python attribution/code/figures/shanxi_strategy_process/draw_figure12.py
python attribution/code/figures/shanxi_week30_case/draw_figure13.py
```

| Entry | Output under `attribution/results/SHANXI/retailer/figures/` |
|---|---|
| Window sensitivity | `window_sensitivity_v6/figure_data.json`, `window_profit_sensitivity.pdf` |
| Scenario 017 strategy process | `shanxi_strategy_process_v6/figure12_strategy_process.pdf`, supporting CSVs |
| Scenario 017 week 30 | `shanxi_week30_case_v4/figure13_key_update.pdf`, supporting CSVs |

All window comparisons use **354 days**, 2024-07-21 through 2025-07-09, and all
50 scenarios. Expected mean profits in CNY million:

| Method | 3 days | 7 days | 14 days |
|---|---:|---:|---:|
| Attribution-guided adaptive | 20.93 | 31.25 | 19.31 |
| Non-attribution adaptive | 20.37 | 30.01 | 18.37 |
| Baseline | 15.20 | 15.20 | 15.20 |
| Rolling stochastic | 19.45 | 19.45 | 19.45 |
| Optimal | 36.96 | 36.96 | 36.96 |

CSV sources and confidence intervals are in [PAPER_RESULTS.md](PAPER_RESULTS.md).
Window groups differ in initialization, inheritance and calibration history;
the comparison does not isolate a causal effect of window length alone.

## 7. Real-world ANEM storage table

This uses **March 2025–January 2026** monthly records, separately from the annual
main comparison. Execute only code cell 4 (zero-based index 3) of
`attribution/code/strategies/ANEM/storage/draw_image.ipynb`. It is self-contained
and reads monthly `summary_adjusted.csv` files. No other notebook cells are needed:

```bash
MPLBACKEND=Agg python - <<'PY'
import json
from pathlib import Path
path = Path('attribution/code/strategies/ANEM/storage/draw_image.ipynb')
notebook = json.loads(path.read_text())
cell = notebook['cells'][3]
assert cell['cell_type'] == 'code'
namespace = {'__name__': '__main__', '__file__': str(path.resolve())}
exec(compile(''.join(cell['source']), str(path) + ':cell4', 'exec'), namespace)
print(namespace['annual_profit'].round(3).to_string())
PY
```

Expected AUD totals: Baseline **4,635,748.427**; Real-world **4,870,012.450**;
Non-attribution **5,041,561.661**; Attribution-guided **5,047,401.534**;
Optimal **6,773,692.615**. The cell applies recorded date exclusions and monthly
policy switches. The saved comparison is
`attribution/results/ANEM/storage/real_world_table_check.json`. The cell calls
neither a solver nor an LLM. It creates a diagnostic chart but does not export
the paper's separate strategy illustration.

## 8. Forecast-scenario figure

```bash
python attribution/code/figures/forecast_scenarios/draw_forecast_scenarios.py \
  --output-dir outputs/figures/forecast_scenarios
```

This reads saved scenarios and writes `forecast_scenarios.pdf`, `.svg`, `.png`,
associated data and `qa.json`. It does not generate new forecast trajectories.
Scenario-generation commands are in [RUNNING_EXPERIMENTS.md](RUNNING_EXPERIMENTS.md).

Trading figures use Times New Roman when available; set `PAPER_FONT_DIR` to an
installed font directory if necessary. Fonts are not distributed. The fallback
serif font can change typography without changing numerical data. Parsing figures
are supplied as archived assets. Figure rendering is not a numerical solver check.

## 9. Numerical replay and new experiments

[RUNNING_EXPERIMENTS.md](RUNNING_EXPERIMENTS.md) provides commands for ANEM fixed,
rolling, Optimal and adaptive deployment replays; Shanxi re-settlement and
3/7/14-day replay; PJM audits and sampled solves; and new API proposals with the
controllers' preparation, submission and chronological acceptance sequence.

Saved policies are a fixed historical realization. The API entry supports new
generation; it does not establish that archived policies were produced by that
API. New calls can produce different policies and profits. Comparisons are
retrospective, conditional on the saved history/scenarios, not independently
blinded confirmation; ANEM method design followed inspection of annual baselines.
ANEM retains offline-corrected forecasts, known actual FCAS and independent
daily initial states. The PJM-labelled case uses NYISO PJM-interface prices and
NASA POWER-estimated PV; see [DATA_SOURCES.md](DATA_SOURCES.md).

## Troubleshooting

| Symptom | Check |
|---|---|
| Missing inputs/cases/source snapshots | Current archive edition and extraction root; run `verify_release.py --with-data` |
| Old absolute path in a record | Preserve the layout/catalog; use the documented runner rather than copying one policy elsewhere |
| Shanxi totals differ | Use 354 common days, not the 361-day full-run totals |
| ANEM storage Baseline is about 7.154 million | Use `australia_fixed_v1` (7.261 million), not the old reference inside the Optimal summary |
| PJM table lacks five methods | Use `rolling_completion_v1/summary`, not the earlier `summary` |
| Missing `gurobipy` during statistics/audit imports | Install `requirements-solver.txt`; an import is distinct from a solve |
| Gurobi license/model-size error | Configure a license suitable for these models before replay |
| Replay output exists | Choose a new output directory |
| `.env` settings ignored | Export variables explicitly; `.env.example` is a template |
| Fresh model results differ | Compare the saved-policy route first; fresh generation is a new experiment |

For mismatches, retain the new output's environment, coverage and error report.
Use numerical tolerances, not byte identity of solver logs or figure metadata.
