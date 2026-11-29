# LLM-Driven Automated Strategy Modeling for Adaptive Power Market Trading

[![Static checks](https://github.com/Markouv/LLM-Driven-Automated-Strategy-Modeling-for-Adaptive-Power-Market-Trading/actions/workflows/static-checks.yml/badge.svg)](https://github.com/Markouv/LLM-Driven-Automated-Strategy-Modeling-for-Adaptive-Power-Market-Trading/actions/workflows/static-checks.yml)

Research code and saved-result reproduction materials for the current APEN manuscript.
本仓库公开代码与精简论文材料；数据及完整实验档案通过单个 Google Drive ZIP 提供。

The framework combines low-hallucination market-rule parsing with attribution-guided
strategy adaptation. The current paper evaluates rule parsing in NER, PJM and
Shanxi, and trading in ANEM thermal, ANEM storage, Shanxi retailer and PJM-labelled
storage + PV cases. Across all parsing models and markets, the saved results
reduce pooled hallucination rate from 16.56% to 6.41%; GPT 5.4 changes from 3.77%
to 1.68%, with final recall 80.20%. These are saved paper results, not a claim
that fresh model calls reproduce identical answers.

## Start here

1. Read [PAPER_RESULTS.md](PAPER_RESULTS.md) for the exact paper-to-result mapping.
2. Get the data and complete experiment ZIP from [DATA_DOWNLOAD.md](DATA_DOWNLOAD.md).
3. Follow [REPRODUCING.md](REPRODUCING.md) for environment setup and the distinct
   statistics, numerical replay and new-authoring workflows.
4. Check source provenance in [DATA_SOURCES.md](DATA_SOURCES.md).

The main branch supplies external API generation and the paper-selected result
layout. Releases v1.0.0 and v1.1.0 remain historical snapshots. Archive availability
and the current upload status are stated in [DATA_DOWNLOAD.md](DATA_DOWNLOAD.md).

## Layout

```text
rule_parsing/
  code/       generation, prompts, cross-evaluation, refinement, coverage, statistics
  results/    small paper tables/figures in Git; complete raw records in the ZIP
attribution/
  code/       LLM clients, scenarios, strategies, experiment controllers, figures
  results/    paper summaries and indices in Git; complete experiments in the ZIP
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
These are the thermal and storage methods used in the paper. Active code and
figure directory names have no experimental version suffix. Historical inputs,
results and frozen sources in the Drive ZIP keep their original names.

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
requests using Python 3.11. Release preparation used static validation only; fresh
installation, API availability and numerical equivalence after execution have
not been newly tested.

## Reproduction scope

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
