# Security-header consistency measurement data

The latest dataset is the **December 5, 2026 rerun with a minimum of eight eligible pages per retained site**. This repository provides data and reproducible tools for the team's analysis and report.

**Latest filtered data: 47 sites, 1,805 eligible pages, 12–40 pages per site.** Every retained site has an eligible homepage and at least eight distinct eligible pages total, including the homepage. The crawler attempted the original 150 domains from [Tranco list PY2NJ](https://tranco-list.eu/list/PY2NJ); 103 domains did not qualify and are excluded from the main tables.

Start with:

- **[Latest page CSV](data/rerun_2026-12-05/exports_min8/pages.csv)** or **[page JSON](data/rerun_2026-12-05/exports_min8/pages.json)**: only eligible pages from qualifying sites. No additional eligibility filter is needed.
- **[Latest site CSV](data/rerun_2026-12-05/exports_min8/sites.csv)** or **[site JSON](data/rerun_2026-12-05/exports_min8/sites.json)**: only the 47 qualifying sites, with coverage and header comparisons.
- [Filtered summary](data/rerun_2026-12-05/exports_min8/summary.json), [difference examples](data/rerun_2026-12-05/exports_min8/difference_examples.csv), and [page-budget data](data/rerun_2026-12-05/exports_min8/page_budget.csv).
- [Inclusion/exclusion audit](data/rerun_2026-12-05/selection.csv) and [latest website inventory](data/rerun_2026-12-05/WEBSITES.md): all 150 sampled domains and the selection outcome.
- [Complete rerun exports](data/rerun_2026-12-05/all_exports/) and [raw JSON](data/rerun_2026-12-05/raw/): audit evidence including failed and low-coverage domains, separate from the filtered data.
- [Data dictionary](DATA_DICTIONARY.md), [process log](PROCESS.md), [sources](SOURCES.md), and [rerun instructions](data/rerun_2026-12-05/README.md).
- **[Download the ZIP handoff](artifacts/netsec-data-handoff.zip)** and [ZIP checksum](artifacts/SHA256SUMS).

The minimum is applied after page review and final-URL deduplication; error responses and repeated URLs do not count. The full rerun made 2,321 page attempts and retained 1,829 eligible pages before site-level filtering. Its main tables exclude sites with fewer than eight eligible pages or without an eligible homepage. Lower page counts do not make observations inherently invalid; the threshold defines a sample with better within-site coverage. Results describe the retained sites, not all sampled domains or the web generally.

The frozen Tranco ranking frame, sample seed, original ranking ZIP, permanent list ID, source snapshots, and hashes are retained. December observations reuse the historical sample; the recorded ranks are not December ranks. The collector follows links recursively across path sections and locks page requests to the canonical HTTPS origin. Header differences alone do not demonstrate security vulnerabilities.

## Reproduce the latest exports and checks offline

Python 3.9+; standard library only. From the repository root:

```sh
python3 -B -m unittest discover -s tests -v
python3 -B -m netsec.analyze --run data/rerun_2026-12-05/raw --output data/rerun_2026-12-05/all_exports
python3 -B -m netsec.validate --run data/rerun_2026-12-05/raw --output data/rerun_2026-12-05/all_exports
python3 -B -m netsec.cohort --run data/rerun_2026-12-05/raw --output data/rerun_2026-12-05/exports_min8 --selection-output data/rerun_2026-12-05/selection.csv --min-pages 8
PYTHONPATH=. python3 -B data/rerun_2026-12-05/verify_exports.py
python3 -B -m netsec.package
```

These commands make no network requests. `-B` avoids writing bytecode to system cache directories. The ZIP has an internal SHA-256 manifest. The independent [cohort validation](data/rerun_2026-12-05/cohort_validation.json) checks the threshold, distinct pages, homepage presence, original response correspondence, CSV/JSON equality, counts, and source hashes.

## Run another fresh collection

Choose a new output directory to avoid reusing completed results:

```sh
python3 -B -m netsec.collect --sample data/sample.csv --output data/new-run --pages 40 --workers 12
python3 -B -m netsec.analyze --run data/new-run --output data/new-all-exports
python3 -B -m netsec.validate --run data/new-run --output data/new-all-exports
python3 -B -m netsec.cohort --run data/new-run --output data/new-filtered-exports --selection-output data/new-selection.csv --min-pages 8
```

Live collection requires network access. It uses bounded GET requests, public HTTPS origins, conservative robots checks, a minimum 0.5-second host delay and longer declared delays, no authentication, and no JavaScript. Existing completed site files are skipped only when resuming an unchanged run. `--help` lists collection limits; `--min-pages` controls the post-collection site threshold.

## Original November collection

The November 12 data remains at [data/exports](data/exports/) and [data/run](data/run/): 150 sampled domains, 2,287 page attempts, and 1,777 eligible pages before any minimum-eight site filter. Its [website inventory](WEBSITES.md) and diagnostic pilot in `data/pilot_robots_redirect/` are preserved. These observations are not mixed into the December dataset. The rerun uses corrected robots handling and a new site inclusion rule, so it is not a controlled temporal comparison.

To reproduce sample selection from the archived ranking:

```sh
python3 -B -m netsec.prepare data/tranco-original.zip --output /tmp/netsec-reproduced-sample.csv
```

The resulting sample CSV should match `data/sample.csv` exactly.
