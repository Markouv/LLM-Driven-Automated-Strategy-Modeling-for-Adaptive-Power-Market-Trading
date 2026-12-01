# Low-hallucination market-rule parsing

Follow [REPRODUCING.md](../REPRODUCING.md) for environment setup, data extraction
and the archived paper statistics. Inspecting the saved results requires no new
LLM calls. Fresh generation is described separately in
[RUNNING_EXPERIMENTS.md](../RUNNING_EXPERIMENTS.md).

## Code

- `code/original`: original generation, cross-evaluation and refinement scripts.
- `code/prompts`: original rule prompts; shared API clients are in `../utils/code/API`.
- `code/reference_coverage`: current and historical coverage construction tools.

The paper-specific statistics collector and figure renderer are outside the
current public distribution. Saved metrics, vote audits, tables and figures can
be inspected under `results/paper` after extracting the downloadable ZIP.

## Inputs and results

All `results/` paths below refer to archive contents, available after extraction;
the result files are excluded from Git. `results/NER`, `results/PJM` and
`results/SHANXI` contain the three rounds.
Round 1 is initial generation; `_refine` directories contain correction outputs
and `_refine_eval` directories contain cross-evaluation. Original batch dates
and names remain in the archive.

The archived `results/paper/PARSING_SOURCES.csv` selects the 39 human-labelled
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
