# Data and complete experiment archive

Download [**APEN_data_and_experiments.zip**](https://drive.google.com/file/d/1gCqmea1XdYAf6LW5X4k3hk-kzxYpheMw/view?usp=sharing) from Google Drive.
The shared file is readable by anyone with the link and is 9,253,440,935 bytes.
The same archive supports code releases **v1.0.0** and **v1.1.0**.
Its original directory names and contents are unchanged. Current source entries
and their matching archive paths are listed in [REPRODUCING.md](REPRODUCING.md).

Use the release's [`data_archive.json`](data_archive.json) for the exact file count and size.
The complete archive includes the existing historical experiment variants as
well as the current paper's inputs and results. It is intentionally larger than
the GitHub repository.

Extract the ZIP **inside the cloned repository**, beside `README.md`. The ZIP
does not add another enclosing `code/` directory:

```text
<repository>/
├── data/{rules,market_data,scenarios,scenario_plans,...}
├── rule_parsing/results/{NER,PJM,SHANXI,coverage,paper,...}
├── attribution/results/{ANEM,PJM,SHANXI,paper_figures,...}
│   └── reproduction_sources/  frozen sources for the seven-day replay preflight
├── ARCHIVE_MANIFEST.json
├── ARCHIVE_CONTENTS.csv
└── ARCHIVE_TIMESTAMPS.sqlite3
```

Use a ZIP64-capable extractor, for example Python 3:

```bash
python -m zipfile -e /path/to/APEN_data_and_experiments.zip .
python utils/code/verify_release.py --with-data
```

The ZIP is 9.25 GB (8.62 GiB). Its contents require approximately
44.12 GiB uncompressed, plus filesystem overhead for roughly 1.88 million files. Keep
additional free space if you retain the ZIP or run new experiments.

`ARCHIVE_CONTENTS.csv` lists every distributed file, its original size, archive
size and any credential redaction. Cache files, system files, machine-local
dependency links and credential configuration files are excluded. If a saved
text record embeds a credential-shaped token, only that token is redacted in
the ZIP; the owner's original file remains unchanged. The archive manifest
identifies each affected file. Numerical experiment values are not recomputed.

`ARCHIVE_TIMESTAMPS.sqlite3` preserves original file times for historical
submission/validation chronology checks. The audit code reads those recorded
times because extraction changes filesystem timestamps. This index documents
the saved chronology; it is not proof against subsequent content modification.

To check every ZIP member and its inventory without extracting or running code:

```bash
python utils/code/release_archive.py verify /path/to/APEN_data_and_experiments.zip
```

See [DATA_SOURCES.md](DATA_SOURCES.md) for source attribution and redistribution
scope, and [REPRODUCING.md](REPRODUCING.md) for the distinct reproduction modes.
