# Low-hallucination market-rule parsing

Follow [REPRODUCING.md](../REPRODUCING.md) for environment setup, data extraction,
commands and expected paper values. The saved-label statistics require no new
LLM calls. Fresh generation is described separately in
[RUNNING_EXPERIMENTS.md](../RUNNING_EXPERIMENTS.md).

## Code

- `code/original`: original generation, cross-evaluation and refinement scripts.
- `code/prompts`: original rule prompts; shared API clients are in `../utils/code/API`.
- `code/reference_coverage`: current and historical coverage construction tools.
- `code/paper_analysis`: the paper statistics collector and table/figure renderer.

From the repository root, after downloading the archive:

```bash
python rule_parsing/code/paper_analysis/collect_parsing_results.py
python rule_parsing/code/paper_analysis/render_parsing_results.py
```

These write derived metrics, vote audits, tables and the parsing-round figure
under `results/paper`. Use a working extraction and retain the downloaded ZIP.

## Inputs and results

`results/NER`, `results/PJM` and `results/SHANXI` contain the three rounds.
Round 1 is initial generation; `_refine` directories contain correction outputs
and `_refine_eval` directories contain cross-evaluation. Original batch dates
and names remain in the archive.

[PARSING_SOURCES.csv](results/paper/PARSING_SOURCES.csv) selects the 39 human-labelled
mathematical-output files and their evaluator directories. The fixed recall
reference is `results/coverage/current`, with cross-round evidence in
`results/coverage/evidence/source_instances.json`: 437 NER, 717 PJM and 437
Shanxi independent rule units. Do not mix historical coverage denominators
from `results/coverage/history` into the current paper tables.

`results/paper/analysis/parsing_metrics.json` contains three-round HR/recall;
`final_round_vote_audit.json` records final-round evaluator votes and unresolved
cases. Tables are in `results/paper/tables`, figures in `results/paper/figures`.
Expected pooled HR is 16.56% to 6.41%; GPT 5.4 HR is 3.77% to 1.68%, with
80.20% final recall. New generations require new labels and correspondence
checks; the saved annotations apply to the distributed outputs only.
