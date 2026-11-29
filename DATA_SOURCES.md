# Data sources and scope

The MIT license in this repository covers the project's own code. It does not
grant additional rights over third-party rule documents, market datasets,
fonts or solver software. The local data archive preserves the materials used
by the experiments; it does not itself establish redistribution permission for
every third-party input. Users must follow the source-specific terms when
reusing or redistributing those materials.

| Material | Location after extraction | Source / meaning |
|---|---|---|
| Australian NER rules | `data/rules/NER` | Source rule documents and processed text; retain document attribution |
| PJM manuals | `data/rules/PJM` | Source manuals and processed sections; retain manual versions |
| Shanxi rules | `data/rules/SHANXI` | Archived market rules and processed settlement / regulation text |
| ANEM prices and dispatch | `data/market_data/ANEM` | AEMO market and dispatch inputs used by the thermal and storage cases |
| Shanxi inputs | `data/market_data/SHANXI` | Saved load, price and medium/long-term trading inputs; source files govern attribution |
| PJM-labelled price case | `data/market_data/NYISO` and `data/scenarios/PJM/storage_pv/scenario_review_v1` | **NYISO PJM interface prices (PTID 61847)**, not a native PJM nodal price series |
| PV availability in that case | Same PJM scene archive | **NASA POWER-based estimated PV**, not measured plant generation |
| Forecast scenarios | `data/scenarios` | Synthetic forecast trajectories on fixed truth histories; keep saved draws for exact paper replay |
| Rule labels and reference sets | `rule_parsing/results` | Human-reviewed mathematical formulations, model evaluations and fixed rule-reference evidence |

The PJM scenario implementation also records archived half-hour price
aggregation and synthetic forecast issuance assumptions. These are available
in `attribution/code/scenario_generation/PJM/storage_pv/scenarios.py` and the
saved scenario metadata. The repository's data description uses those actual
sources; it does not alter the paper manuscript stored outside this repository.

The four main trading cases are ANEM thermal, ANEM storage, Shanxi retailer and
PJM-labelled storage + PV. Shanxi thermal and other historical runs are
supplementary material. See [PAPER_RESULTS.md](PAPER_RESULTS.md) for the exact
periods, strategies and result versions used by the current paper.

Official source portals: [AEMO NEMWeb](https://nemweb.com.au/),
[AEMC National Electricity Rules](https://www.aemc.gov.au/regulation/energy-rules/national-electricity-rules),
[PJM manuals](https://www.pjm.com/library/manuals),
[NYISO market data](https://www.nyiso.com/energy-market-operational-data),
[NASA POWER](https://power.larc.nasa.gov/).

If an input cannot be redistributed, document its original acquisition method
and provide an authorized substitute or access instructions. Do not claim full
input reproducibility from the GitHub source alone.
