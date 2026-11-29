# Data and experiment archive

The main branch uses the **paper-selected** archive edition. A replacement ZIP
has been prepared locally; its upload to Google Drive is pending. The existing
[Google Drive link](https://drive.google.com/file/d/1gCqmea1XdYAf6LW5X4k3hk-kzxYpheMw/view?usp=sharing)
is the earlier release address used with v1.0.0 and v1.1.0. Its current
availability could not be verified during this update. The earlier archive
contained historical variants and development records and must not be mistaken
for the cleaned archive described below. See `data_archive.json` for
the replacement's size, inventory and publication status.

The paper-selected archive retains rule-parsing outputs, human labels and
cross-evaluations; market/scenario inputs; submitted and deployed policies;
acceptance records; solver decisions, models and settlements; and paper figure
data. Development conversations and coordination files are excluded. Personal
text metadata is normalized in the distributed copies. This does not change
numerical observations, policy arithmetic, acceptance outcomes or paper totals.

For the two standalone ANEM rolling comparisons it retains only calibrated
thermal rolling and uncalibrated storage rolling. The calibrated storage inputs
and decisions needed by adaptive initialization/validation/fallback remain under
`ANEM/storage/reference_baseline/australia_adaptive_v1`. They are dependencies,
not a second paper comparator. Other markets and necessary paper inputs remain.

The replacement contains 1,843,264 payload files and is
8,607,278,071 bytes (8.02 GiB). Uncompressed file
contents and metadata total about 40.56 GiB, before filesystem overhead.

After the replacement is available, extract its ZIP **inside a clean clone**,
beside `README.md`. Do not overlay it onto an older extracted archive: an
extractor cannot remove the files omitted from the new edition.

```text
<repository>/
├── data/{rules,market_data,scenarios,scenario_plans,...}
├── rule_parsing/results/{NER,PJM,SHANXI,coverage,paper,...}
├── attribution/results/{ANEM,PJM,SHANXI,paper_figures,...}
│   └── reproduction_sources/
├── ARCHIVE_MANIFEST.json
├── ARCHIVE_CONTENTS.csv
└── ARCHIVE_TIMESTAMPS.sqlite3
```

Use a ZIP64-capable extractor:

```bash
python -m zipfile -e /path/to/APEN_data_and_experiments.zip .
python utils/code/verify_release.py --with-data
```

`ARCHIVE_CONTENTS.csv` lists the distributed files and their sizes.
`ARCHIVE_TIMESTAMPS.sqlite3` retains original recorded file times for chronology
checks; normalized text is not claimed to be byte-identical to the old archive.
The timestamps do not authenticate authorship or prove independent blinding.
Saved policies support numerical replay; the new API generation entry does not
establish that historical policies originated from that API.

To check ZIP integrity and the inventory without running any experiment:

```bash
python utils/code/release_archive.py verify /path/to/APEN_data_and_experiments.zip
```

See [DATA_SOURCES.md](DATA_SOURCES.md) for source attribution and redistribution
scope, and [REPRODUCING.md](REPRODUCING.md) for replay and new-generation workflows.
