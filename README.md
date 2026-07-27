# AI for EL Market

This repository accompanies the paper **"LLM-Driven Automated Strategy Modeling for Adaptive Power Market Trading"**. It implements an **LLM-driven framework for transparent trading strategy adaptation grounded in power market rules**.

Within the framework, unstructured market rules are first converted into structured mathematical formulations through a **low-hallucination market rule parsing method**. The verified formulations then serve as the rule-grounded basis for transparent trading strategies. When market conditions change, an **attribution-driven strategy adaptation** module diagnoses profit loss and guides targeted LLM-assisted strategy revision.

This public repository is a research artifact rather than a packaged software product. It preserves the code, prompts, datasets, generated formulations, attribution reports, and backtesting outputs used to reproduce the workflow across Australian NEM/AEMO-style, PJM, and Shanxi market cases.

## 0. Paper Highlights

- An LLM-driven framework enables transparent trading strategy adaptation grounded in power market rules.
- A low-hallucination rule parsing method converts market rules into mathematical formulations through heterogeneous generation, cross-evaluation, and iterative correction.
- Attribution feedback enables more effective strategy adaptation than non-attribution feedback.
- The reported case studies show a near-0% hallucination rate after cross-correction and a 3.9%–22.2% reduction in profit optimality gap relative to baseline strategies.
- In the Australian storage case, the attribution-guided adaptive strategy outperforms the real-world benchmark by 2.6%.

## 1. Repository Scope in the Language of the Paper

There are three major experiment layers in this repository:

1. **Rule-to-model generation and evaluation**
   Starting from market rule text files in `cot/rules/`, the project asks multiple LLMs to extract structured JSON, convert that JSON into mathematical optimization models, and then cross-evaluate the outputs across models.

2. **Attribution -> reflection -> refinement -> extraction -> code generation**
   For scenario-specific strategy experiments (for example Shanxi Fire), the repository first diagnoses why a strategy fails under forecast error, then asks an LLM to propose improvements, refines the strategy description, extracts an updated mathematical model, and finally generates revised strategy code.

3. **Scenario backtests and result archives**
   The generated strategy code is stored under `model_result/code_result/code/` together with per-day settlement JSON files, monthly `summary_adjusted.csv` files, heuristic variants, and plotting notebooks.

## 2. Repository Structure

### Core code

- `cot/API/`
  Unified model API wrapper. `api.py` defines model names, temperature/max-token defaults, proxy settings, and provider-specific client initialization.

- `cot/prompt/`
  Prompt templates used by rule extraction, evaluation, refinement, and code generation.

- `cot/rules/`
  Source rule text used by the LLM pipelines.

- `cot/structured_generation_eval.py`
  Main rule-to-model generation script. It produces structured JSON, mathematical models, and first-round cross-model evaluation outputs.

- `cot/refine.py`
  Uses evaluation results to produce refined objectives, constraints, and variables/parameters.

- `cot/refine_eval.py`
  Re-evaluates the refined outputs.

- `cot/attribution/`
  Scenario-specific attribution scripts. These compare predicted vs actual conditions, quantify objective degradation, locate the most sensitive constraints, and summarize which forecast features break the strategy.

- `cot/reflection/strategy_client.py`
  Converts attribution reports into strategy-improvement advice.

- `cot/refinement/refinement_client.py`
  Turns the advice report into a refined strategy logic document.

- `cot/extract/extract_client.py`
  Converts the refined strategy logic back into a structured mathematical model.

- `cot/code_refine/code_refine_client.py`
  Uses the refined mathematical description to rewrite strategy code.

- `cot/run_pipeline.sh`
  The closest thing to an end-to-end entry point. It currently wires together the full Shanxi Fire pipeline.

- `cot/uncertainty_analyze/`
  A separate uncertainty-analysis workflow that diagnoses prediction quality with tool-augmented LLM reasoning.

### Result archives

- `model_result/model_eval_result/`
  Rule-to-model generation, refinement, and evaluation artifacts.

- `model_result/code_result/code/`
  Final strategy code, simulation outputs, settlement summaries, heuristic variants, and plotting notebooks.

### Data

- `data/`
  Large local datasets for SHANXI, PJM, AEMO, and other scenarios.
  The directory is distributed separately because several source files exceed GitHub's normal size limits.

## 3. Scenario Mapping

The repository mixes several market scenarios. The most important mapping is:

### Shanxi

- Rule texts:
  - `cot/rules/rule_shanxi/shanxi_jiesuan.txt`
  - `cot/rules/rule_shanxi/shanxi_lingshou.txt`
  - `cot/rules/rule_shanxi/shanxi_tiaopin.txt`
  - `cot/rules/rule_shanxi/shanxi_xianhuo.txt`
- Strategy templates:
  - `cot/rules/rule_shanxi/Fire/strategy_optimal.txt`
  - `cot/rules/rule_shanxi/Retailor/strategy_optimal.txt`
- Attribution entry points:
  - `cot/attribution/attribution_shanxi_fire.py`
  - `cot/attribution/attribution_shanxi_retailor.py`
- Rule-to-model result directories:
  - `model_result/model_eval_result/result_shanxi_jiesuan_20260609*`
  - `model_result/model_eval_result/result_shanxi_lingshou_20260606*`
  - `model_result/model_eval_result/result_shanxi_tiaopin_20260608*`
  - `model_result/model_eval_result/result_shanxi_xianhuo_20260607*`
- Code-level backtests:
  - `model_result/code_result/code/rule_shanxi/Fire`
  - `model_result/code_result/code/rule_shanxi/Retailor`

### PJM

- Rule texts:
  - `cot/rules/rule_pjm/pjm_m10_clean.txt`
  - `cot/rules/rule_pjm/pjm_m11_clean_part1.txt`
  - `cot/rules/rule_pjm/pjm_m11_clean_part2.txt`
  - `cot/rules/rule_pjm/pjm_m12_clean.txt`
  - `cot/rules/rule_pjm/pjm_m15_clean_part1.txt`
  - `cot/rules/rule_pjm/pjm_m15_clean_part2.txt`
- Strategy template:
  - `cot/rules/rule_pjm/Storage+PV/strategy_optimal.txt`
- Attribution entry point:
  - `cot/attribution/attribution_pjm.py`
- Rule-to-model result directories:
  - `model_result/model_eval_result/result_pjm_m10_clean_20260319*`
  - `model_result/model_eval_result/result_pjm_m11_clean_part1_20260321*`
  - `model_result/model_eval_result/result_pjm_m11_clean_part2_20260321*`
  - `model_result/model_eval_result/result_pjm_m12_clean_20260320*`
  - `model_result/model_eval_result/result_pjm_m15_clean_part1_20260321*`
  - `model_result/model_eval_result/result_pjm_m15_clean_part2_20260321*`
- Code-level backtests:
  - `model_result/code_result/code/rule_pjm/Storage+PV`

### NER / AEMO-style scenarios

- Rule texts:
  - `cot/rules/rule_ner/ner_part1.txt`
  - `cot/rules/rule_ner/ner_part2.txt`
  - `cot/rules/rule_ner/ner_part3.txt`
- Strategy templates:
  - `cot/rules/rule_ner/Battery/strategy_optimal.txt`
  - `cot/rules/rule_ner/BW/strategy_optimal.txt`
- Attribution entry points:
  - `cot/attribution/attribution_ner_battery.py`
  - `cot/attribution/attribution_ner_BW.py`
- Rule-to-model result directories:
  - `model_result/model_eval_result/result_ner_part1_20260331*`
  - `model_result/model_eval_result/result_ner_part2_20260331*`
  - `model_result/model_eval_result/result_ner_part3_20260331*`
- Code-level backtests:
  - `model_result/code_result/code/rule_ner/Battery`
  - `model_result/code_result/code/rule_ner/BW`

### Earlier generic rule experiments

- `cot/rules/rule1/`, `cot/rules/rule2/`, `cot/rules/rule3_guangdong_*`
- These contain older or more generic rule extraction/evaluation experiments and are useful as references when understanding prompt and JSON schema evolution.

## 4. Required Environment

### Python

The shell scripts assume Python 3.11 by default.

Recommended setup:

```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
```

### Python packages observed in the repository

There is no single pinned `requirements.txt`, but the code imports at least the following libraries across different workflows:

- `gurobipy`
- `numpy`
- `pandas`
- `httpx`
- `openai`
- `anthropic`
- `google-genai`
- `dashscope`
- `playwright`
- `beautifulsoup4`
- `Pillow`
- `pdf2image`
- `PyMuPDF` (`fitz`)
- `scipy`
- `sympy`
- `tiktoken`
- `codebleu`

The exact set you need depends on which experiment family you run.

### Solver requirement

A large fraction of the scenario strategy code imports or depends on **Gurobi**. For any attribution or backtest workflow that solves optimization models, install Gurobi and make sure a valid license is available.

### Optional provider SDKs

`cot/API/api.py` can initialize multiple providers, including Claude, GPT, Gemini, Grok, Qwen, DeepSeek, Kimi, and Seed. Install only the SDKs required by the providers you actually use.

### Browser requirement for crawling utilities

Some utilities use Playwright. If you run them, also execute:

```bash
playwright install
```

## 5. API and Local Configuration

### Multi-model API wrapper

`cot/API/api.py` is the central model wrapper. Before any LLM-based reproduction, review and edit:

- `API_KEYS`
- `MODEL_CONFIGS`
- proxy settings such as `http://127.0.0.1:7897`
- provider base URLs such as `https://api.uniapi.io/v1`

If you do not use a local proxy, remove or modify the proxy entries first.

### SiliconFlow configuration

For utilities that read `cot/utils/config.json`, copy:

```bash
cp cot/utils/config.example.json cot/utils/config.json
```

Then fill in your own credentials.

### Important reproducibility caveat

Several experiment scripts are not fully parameterized. In particular, the following values are often hard-coded and must be edited before rerunning a different scenario:

- `rule_name`
- `chunk_tag`
- `time_str`
- `input_dir`
- `output_dir`
- scenario-specific absolute paths

This affects scripts such as:

- `cot/structured_generation_eval.py`
- `cot/refine.py`
- `cot/refine_eval.py`
- some attribution and test scripts

## 6. Data Setup

The public repository stores data outside Git.

- Download archive: [code-public-data.zip](https://drive.google.com/file/d/1fxgKDS_UZLLmXHj6jht5maAx-BVessf0/view?usp=sharing)
- Extract it so that the repository root contains a `data/` directory.

Expected layout includes at least:

- `data/SHANXI/`
- `data/PJM/`
- `data/AEMO/`

After extraction, the following paths should exist relative to the repository root:

```text
data/SHANXI
data/PJM
data/AEMO/PRICE
data/AEMO/BID
```

### Important caveat for NER battery scripts

Some NER battery attribution scripts still reference an absolute local path like `/Users/markov/Desktop/AI/AI for EL Market/code/data/...`.
If you reproduce on another machine, you must either:

1. rewrite those paths to relative repository paths, or
2. recreate the same directory layout locally.

## 7. Framework Overview

The paper describes the repository as a transparent modeling-and-adaptation chain. In repository terms, the broad workflow is:

1. Start from a rule text or an existing strategy.
2. Run optimization / attribution analysis to determine why prediction error hurts performance.
3. Ask an LLM to produce improvement advice.
4. Refine the strategy logic using the advice.
5. Extract the refined logic into a structured mathematical model.
6. Generate revised strategy code.
7. Backtest the generated code and compare daily/monthly settlement summaries.
8. Optionally run multi-model rule extraction and multi-round evaluation/refinement loops for benchmark scenarios.

## 8. Attribution-Guided Transparent Trading Strategy Adaptation: Shanxi Fire Example

If you want one concrete end-to-end experiment that connects attribution, LLM refinement, extraction, and code generation, start with the Shanxi Fire pipeline.

### Step 1. Prepare data and API credentials

Make sure:

- `data/SHANXI/` exists
- `cot/API/api.py` contains valid keys for the model(s) you will use
- Gurobi works in your Python environment

### Step 2. Run the full pipeline

From the `cot/` directory:

```bash
bash run_pipeline.sh 202505 "20250510,20250511,20250512,20250513,20250514,20250515,20250516,20250517,20250518,20250519,20250520,20250521,20250522"
```

What `run_pipeline.sh` does internally:

1. Calls `cot/attribution/run_attribution.sh`
2. Runs `cot/reflection/strategy_client.py`
3. Runs `cot/refinement/refinement_client.py`
4. Runs `cot/extract/extract_client.py`
5. Runs `cot/code_refine/code_refine_client.py`

### Step 3. Inspect pipeline outputs

The pipeline writes:

- Attribution report:
  `cot/attribution/attribution_shanxi/Fire/batch_attribution_report_<timestamp>.md`
- Improvement advice:
  `cot/reflection/reflection_shanxi/Fire/strategy_advice_<timestamp>.md`
- Refined strategy description:
  `cot/refinement/refinement_shanxi/Fire/strategy_refined_<timestamp>.md`
- Extracted mathematical model:
  `cot/extract/extract_shanxi/Fire/extract_model_<timestamp>.md`
- Generated strategy code:
  `cot/code_refine/code_refine_shanxi/Fire/code_refine_<timestamp>.py`

### Step 4. Interpret the attribution report

The batch attribution report answers:

- how much the objective value deteriorated under forecast error
- which constraint is most sensitive in each period
- which forecast feature is the worst predictor
- whether the strategy should switch from aggressive arbitrage logic to rule-driven or robust logic

A representative report already exists at:

- `cot/attribution/attribution_shanxi/Fire/batch_attribution_report_20260621_181952.md`

Typical signals in these reports include:

- `目标值差异`: realized degradation compared with predicted conditions
- `最敏感约束`: the constraint most responsible for failure
- `最差预测`: the forecast feature whose error is most harmful
- per-feature `MAE`, `RMSE`, `MBE`, normality, heavy-tail diagnostics, and a recommended mitigation strategy

## 9. Low-Hallucination Market Rule Parsing Workflow

The paper refers to this workflow as the **low-hallucination market rule parsing method**. In repository form, it becomes the rule-text -> JSON -> mathematical model -> cross-evaluation -> refinement -> re-evaluation loop.

### Step 1. Choose a rule corpus

Examples:

- PJM manual chunks under `cot/rules/rule_pjm/*.txt`
- NER chunks under `cot/rules/rule_ner/*.txt`
- Shanxi rule chunks under `cot/rules/rule_shanxi/*.txt`

### Step 2. Edit the experiment tags

Before running the benchmark scripts, edit the following in each script:

- `rule_name`
- `chunk_tag`
- `time_str`

The three main scripts are:

- `cot/structured_generation_eval.py`
- `cot/refine.py`
- `cot/refine_eval.py`

### Step 3. Run first-round generation and evaluation

```bash
cd cot
python3.11 structured_generation_eval.py
```

This script performs several sub-steps:

1. Reads the selected rule text.
2. Asks each configured LLM to generate a structured JSON summary.
3. Converts each summary into a mathematical model.
4. Uses each evaluation model to score each generation model on:
   - optimization objective
   - explicit and implicit constraints
   - variables and parameters
5. Writes aggregated score files and raw evaluation outputs.

### Step 4. Run refinement

```bash
python3.11 refine.py
```

This script reads the first-round evaluation outputs and performs majority-vote style filtering and targeted refinement for:

- objective terms
- explicit constraints
- implicit constraints
- variables and parameters

### Step 5. Run refined re-evaluation

```bash
python3.11 refine_eval.py
```

This script asks the evaluation models to score the refined outputs again.

### Step 6. Inspect the output directory chain

The output naming convention is extremely important:

- `result_<tag>_<date>`
  first-round generation artifacts
- `result_<tag>_<date>_refine`
  direct refinement outputs
- `result_<tag>_<date>_refine_eval`
  evaluation of the first refinement stage
- `result_<tag>_<date>_refine_eval_refine`
  second-round refined outputs after evaluation feedback
- `result_<tag>_<date>_refine_eval_refine_eval`
  final re-evaluation of the re-refined outputs

Examples already present in the repository:

- `model_result/model_eval_result/result_pjm_m10_clean_20260319_refine_eval_refine_eval`
- `model_result/model_eval_result/result_ner_part1_20260331_refine_eval_refine_eval`
- `model_result/model_eval_result/result_shanxi_jiesuan_20260609_refine_eval_refine_eval`

## 10. Attribution Diagnosis Scripts by Scenario

If you want to reproduce only the attribution stage in the paper, you can run the diagnosis modules directly without executing the full closed-loop adaptation workflow.

### Shanxi Fire

```bash
cd cot/attribution
python3.11 attribution_shanxi_fire.py --batch_dates 20250510,20250511,20250512 --timestamp 20260727_demo
```

Outputs:

- `cot/attribution/attribution_shanxi/Fire/batch_attribution_report_<timestamp>.md`

### Shanxi Retailor

```bash
cd cot/attribution
python3.11 attribution_shanxi_retailor.py --batch_dates 20241201,20241202,20241203 --timestamp 20260727_demo
```

Outputs:

- `cot/attribution/attribution_shanxi/Retailor/batch_attribution_report_<timestamp>.md`

### PJM Storage+PV

```bash
cd cot/attribution
python3.11 attribution_pjm.py --batch_dates 20250601,20250602,20250603 --timestamp 20260727_demo
```

Outputs:

- `cot/attribution/attribution_pjm/Storage+PV/batch_attribution_report_<timestamp>.md`

### NER Battery

```bash
cd cot/attribution
python3.11 attribution_ner_battery.py --batch_dates 20250201,20250202,20250203 --timestamp 20260727_demo
```

Outputs:

- `cot/attribution/attribution_ner/Battery/batch_attribution_report_<timestamp>.md`

### NER BW

Use the analogous script:

```bash
cd cot/attribution
python3.11 attribution_ner_BW.py --batch_dates <comma-separated dates> --timestamp 20260727_demo
```

## 11. How to Read the Saved Case Outputs

### A. Attribution reports

These are markdown reports under `cot/attribution/...`.

They summarize:

- objective degradation under forecast error
- sensitive constraints
- bad predictors / broken assumptions
- forecast error diagnostics
- recommended design changes

### B. Structured model JSON outputs

Files such as:

- `rule_pjmpjm_m10_clean_mathematical_model.json`
- `rule_nerner_part1_mathematical_model.json`
- `rule_shanxishanxi_jiesuan_mathematical_model.json`

contain, for each generation model:

- `optimization_objective`
- `explicit_constraints`
- `implicit_constraints`
- `variables_and_parameters`
- sometimes `evaluation_label` fields such as `Consistent`

The first-round mathematical model JSON tells you what each LLM believed the rule implied. The later `_refine_eval_refine_eval` directories tell you what survived after repeated cross-model critique.

### C. Evaluation JSON files

You will also see files like:

- `*_objective_eval.json`
- `*_constraint_eval.json`
- `*_variable_and_parameter_eval.json`
- `*_objective_evaluation.json`
- `*_constraint_evaluation.json`
- `*_variable_and_parameter_evaluation.json`

The naming varies slightly across experiment generations, but the semantic split is stable:

- objective quality
- constraint quality
- variable/parameter quality

### D. Code-level backtest outputs

Scenario strategy directories under `model_result/code_result/code/` usually contain:

- `strategy_old.py`: baseline strategy
- `strategy_improveN.py`: successive LLM-refined strategy versions
- `strategy_improveN_heuristic.py`: heuristic stabilizations of those versions
- `strategy_optimal.py`: benchmark or optimized reference strategy
- `results_forecast*` or `results_forcast*`: per-day simulation outputs
- `summary_adjusted.csv`: monthly summary tables
- `draw_image.ipynb`: plotting notebooks

#### Example: PJM monthly summary files

In `model_result/code_result/code/rule_pjm/Storage+PV/results_forecast/results_forecast_202506/summary_adjusted.csv`, each row is one day and common columns include:

- `day_ahead_energy_settlement`
- `real_time_deviation_settlement`
- `real_time_degradation_cost`
- `total_settlement`
- `strategy_objective`
- `delta_vs_strategy_objective`

Interpretation:

- `total_settlement` is realized settlement
- `strategy_objective` is what the optimization objective predicted or targeted
- `delta_vs_strategy_objective` measures the gap between realized and targeted value
  - large negative values indicate the implemented strategy underperformed its own internal objective expectation

#### Example: NER Battery monthly summary files

In `model_result/code_result/code/rule_ner/Battery/results_forcast/results_forcast_bias_corrected_202502/summary_adjusted.csv`, common columns include:

- `original_objective`
- `price_taker_spot_revenue`
- `price_taker_fcas_revenue`
- `price_taker_degradation_cost`
- `price_taker_objective`
- `delta_vs_objective`
- `max_soc_balance_residual`
- SOC bound violation columns

Interpretation:

- `delta_vs_objective` shows realized deviation from the original objective
- SOC residual and bound-violation columns help verify feasibility
- near-zero residuals usually indicate numerically consistent battery state transitions

## 12. Suggested Reproduction Order

If you want a disciplined reproduction instead of running everything at once, use this order:

1. **Environment only**
   - create Python 3.11 environment
   - install dependencies
   - verify Gurobi
   - verify API access

2. **Data only**
   - download and extract `data/`
   - confirm `data/SHANXI`, `data/PJM`, `data/AEMO`

3. **Attribution sanity check**
   - run one batch attribution script with 2-3 dates
   - confirm a markdown report is produced

4. **Full Shanxi Fire pipeline**
   - run `bash cot/run_pipeline.sh ...`
   - confirm all five stage outputs are produced

5. **Rule-to-model benchmark**
   - choose one corpus, such as `pjm_m10_clean`
   - edit tags in `structured_generation_eval.py`, `refine.py`, and `refine_eval.py`
   - run the three scripts in order
   - inspect the `result_* -> _refine -> _refine_eval -> _refine_eval_refine -> _refine_eval_refine_eval` chain

6. **Code-level backtest reading**
   - compare `strategy_old.py` with `strategy_improveN.py`
   - inspect `summary_adjusted.csv`
   - visualize with `draw_image.ipynb` if needed

## 13. Paper-Aligned Reading of the Included Results

This public snapshot already includes the main categories of artifacts discussed in the paper, including:

- multi-round rule-to-model outputs for PJM, NER, and Shanxi corpora
- Shanxi Fire / Retailor attribution reports and generated refinement artifacts
- PJM Storage+PV monthly simulation summaries
- NER Battery monthly simulation summaries
- multiple generations of LLM-refined strategy code (`improve1`, `improve2`, ..., heuristic variants)

In other words, you can do both:

1. **artifact inspection**: read the existing reports and outputs without rerunning the expensive API workflows
2. **full rerun**: regenerate selected pieces from raw rule text, data, and strategy templates

## 14. Practical Limitations and Reproducibility Caveats

Before attempting a clean rerun, keep the following in mind:

- The repository is an experiment archive, so many scripts depend on manual editing of scenario tags.
- Exact reproduction of LLM output is unlikely because model versions and external APIs drift over time.
- Some provider names in `cot/API/api.py` may require your own routing endpoints and credentials.
- Some scenario scripts still contain local absolute paths and should be normalized before cross-machine use.
- Some code generation outputs are snapshots rather than clean CLI tools.
- There is no single orchestration layer for every scenario; `cot/run_pipeline.sh` covers only one canonical chain.

## 15. Minimal Reproduction Checklist

If you only need a short actionable checklist, use this one:

```bash
# 1. environment
python3.11 -m venv .venv
source .venv/bin/activate

# 2. install core packages (adjust as needed)
pip install numpy pandas httpx openai gurobipy

# 3. configure APIs
#    edit cot/API/api.py
#    copy cot/utils/config.example.json -> cot/utils/config.json if needed

# 4. restore data
#    download and extract code-public-data.zip into repo root

# 5. test one attribution run
cd cot/attribution
python3.11 attribution_shanxi_fire.py --batch_dates 20250510,20250511 --timestamp smoke_test

# 6. run full Shanxi Fire pipeline
cd ..
bash run_pipeline.sh 202505 "20250510,20250511,20250512"
```

Replace the dates, rule tags, and model configuration according to your target scenario.

## 16. License

MIT
