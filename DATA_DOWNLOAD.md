# Data and experiment archive

Download the current **paper-selected** archive:

**[APEN_data_and_experiments.zip — Google Drive](https://drive.google.com/file/d/1UqG0pK6K1G56PeZcfuLsOa8QPrN4uVOw/view?usp=drive_link)**

The file is shared for anyone with the link to read. Use Drive's Download action;
large ZIPs may not have a browser preview. This archive matches the current
`main` layout. The earlier v1.0.0/v1.1.0 link is a historical edition.
See `data_archive.json` for the current URL, size and contents.

The paper-selected archive retains rule-parsing outputs, human labels and
cross-evaluations; market/scenario inputs; submitted and deployed policies;
acceptance records; solver decisions, models and settlements; and paper figure
data.

Rule-parsing paper statistics, tables and figures under
`rule_parsing/results/paper` are supplied in this ZIP. They are excluded from
the current Git checkout and can be inspected after extraction.

Trading publication figures and supporting data are also supplied in the ZIP.
The four-case figure archive retains the directory name
`attribution/results/paper_figures/overall_profit_four_cases_v1`; other figure
records are under `attribution/results/SHANXI/retailer/figures` and
`attribution/results/scenario_figures`. Dedicated drawing scripts and these
figure assets are outside the current Git checkout.

For the two standalone ANEM rolling comparisons it retains only calibrated
thermal rolling and uncalibrated storage rolling. The calibrated storage inputs
and decisions needed by adaptive initialization/validation/fallback remain under
`ANEM/storage/reference_baseline/australia_adaptive_v1`. They are dependencies,
not a second paper comparator. Other markets and necessary paper inputs remain.

The archive contains 1,843,264 payload files and is
8,607,277,888 bytes (8.02 GiB). Uncompressed file
contents and metadata total about 40.56 GiB, before filesystem overhead.

Extract the ZIP **inside a clean clone**, beside `README.md`.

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
checks. They are not a claim of byte identity to every historical record.
The timestamps do not authenticate authorship or prove independent blinding.
Saved policies support numerical replay; the new API generation entry does not
establish that historical policies originated from that API.

To check ZIP integrity and the inventory without running any experiment:

```bash
python utils/code/release_archive.py verify /path/to/APEN_data_and_experiments.zip
```

See [DATA_SOURCES.md](DATA_SOURCES.md) for source attribution and redistribution
scope. Follow [REPRODUCING.md](REPRODUCING.md) to inspect archived statistics and
figures and check selected trading summaries, or
[RUNNING_EXPERIMENTS.md](RUNNING_EXPERIMENTS.md) to replay saved policies and
configure new model-generation experiments.
