# LLM-Driven Automated Strategy Modeling for Adaptive Power Market Trading

[![Static checks](https://github.com/Markouv/LLM-Driven-Automated-Strategy-Modeling-for-Adaptive-Power-Market-Trading/actions/workflows/static-checks.yml/badge.svg)](https://github.com/Markouv/LLM-Driven-Automated-Strategy-Modeling-for-Adaptive-Power-Market-Trading/actions/workflows/static-checks.yml)

Research code and reproduction materials for the current APEN manuscript.
Code and experiment indices are in Git; complete inputs, experimental records,
paper statistics and figures are distributed in a single downloadable ZIP.

The framework combines low-hallucination market-rule parsing with attribution-guided
strategy adaptation. The current paper evaluates rule parsing in NER, PJM and
Shanxi, and trading in ANEM thermal, ANEM storage, Shanxi retailer and PJM-labelled
storage + PV cases. Across all parsing models and markets, the saved results
reduce pooled hallucination rate from 16.56% to 6.41%; GPT 5.4 changes from 3.77%
to 1.68%, with final recall 80.20%. These are saved paper results, not a claim
that fresh model calls reproduce identical answers.

## Start here

1. Follow [REPRODUCING.md](REPRODUCING.md) from a clean checkout: install Python
   dependencies, extract the archive, check the inputs, inspect archived
   statistics and figures, and check selected trading summaries.
   Each step lists the available commands, files and expected values.
2. Download [APEN_data_and_experiments.zip from Google Drive](https://drive.google.com/file/d/1UqG0pK6K1G56PeZcfuLsOa8QPrN4uVOw/view?usp=drive_link).
   See [DATA_DOWNLOAD.md](DATA_DOWNLOAD.md) for the size and extraction layout.
3. Use [RUNNING_EXPERIMENTS.md](RUNNING_EXPERIMENTS.md) for numerical replay and
   new external API experiments, with separate output directories.
4. Use [PAPER_RESULTS.md](PAPER_RESULTS.md) to locate each paper experiment's
   code, inputs and results; [DATA_SOURCES.md](DATA_SOURCES.md) describes data provenance.

The main branch supplies external API generation and the paper-selected result
layout. Releases v1.0.0 and v1.1.0 remain historical snapshots. Use the current
paper-selected ZIP linked above with these main-branch instructions.

## Layout

```text
rule_parsing/
  code/       generation, prompts, cross-evaluation, refinement, coverage
  results/    raw records, paper statistics, tables and figures in the ZIP
attribution/
  code/       LLM clients, scenarios, strategies, experiment controllers
  results/    experiment indices in Git; complete results and figures in the ZIP
utils/
  code/       shared API, portable paths, archive and static verification tools
data/         README in Git; complete inputs and saved scenarios in the ZIP
```

Environment folders, credentials and full experiment results are excluded by
`.gitignore`. Historical path references
inside saved records are resolved by `utils/code/workspace_paths.py` through a portable catalog. The original root recorded in `path_catalog.json` is a
compatibility alias, not a required local directory.

The public code contains one rolling stochastic entry per Australian asset:
`attribution/code/experiments/ANEM/thermal/rolling_stochastic/run.py` and
`attribution/code/experiments/ANEM/storage/rolling_stochastic/run.py`.
These are the thermal and storage methods used in the paper. Historical inputs,
results and frozen sources in the Drive ZIP keep their recorded names.

## Environment and validation

Use Python 3.11.8. Start with `requirements.txt`; add `requirements-solver.txt`
for numerical replay or `requirements-llm.txt` for new LLM calls. Optional legacy
utilities use `requirements-optional.txt`. Configure your own keys with the
`.env.example` template; keys and local proxy addresses are not embedded in
public source files.

```bash
python utils/code/verify_release.py
# After extracting the complete ZIP:
python utils/code/verify_release.py --with-data
```

These commands parse source files and check paths, file inventories and frozen
source snapshots. They do not call language models, run optimizers or recompute
experiment results. GitHub Actions runs the source-only check on pushes and pull
requests using Python 3.11. Static checks do not verify provider availability
or numerical equivalence after execution.

## Reproduction scope

Paper statistics, evaluator-vote audits, tables and publication figures are
available for inspection in the downloadable archive. The paper-specific
parsing statistics collector and publication-figure drawing scripts are outside
the current public distribution. Numerical replay, new-experiment entries and
the original strategy notebooks remain available.

The exact-paper route uses saved human annotations, model evaluations, frozen
strategies and saved inputs. New proposals use the original OpenAI-compatible client through
`attribution/code/llm/generate_proposal.py`; the original multi-stage clients
also remain under `attribution/code/llm`. Saved policies are a fixed historical
realization. The API entry is for new generation and does not establish that
archived policies were produced by that API. The PJM audit scripts include sampled solver
replays and are not an all-case end-to-end runner. The original supplementary
Shanxi thermal workflow is separate from the four main trading cases.

The PJM-labelled experiment uses NYISO PJM interface prices and NASA POWER-based
estimated PV. It should not be described as native PJM nodal prices and measured
plant PV. The complete data description is in [DATA_SOURCES.md](DATA_SOURCES.md).

## License and citation

Project-owned code is MIT licensed; see [LICENSE](LICENSE). Third-party data,
rule documents, solver software and fonts retain their own terms. See
[CITATION.cff](CITATION.cff) for the accompanying manuscript citation.
