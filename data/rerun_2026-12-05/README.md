# Historical December 5 rerun

**This is the earlier 47-site dataset. For the paper, use the [final 200-site dataset](../scaled_2026-12-05/exports_min12/README.md).**

**Completed: 47 retained sites, 1,805 eligible pages, 12–40 pages per site.** All 150 original domains were attempted; 103 did not meet the inclusion rule.

Use `exports_min8/pages.csv` (or `pages.json`) and `exports_min8/sites.csv` (or `sites.json`) for the new analysis. A retained site must have an eligible homepage and at least **8 distinct eligible pages total, including the homepage**, after review. Every row of the filtered page table is eligible; domains below the cutoff are absent from both main tables.

`exports_min8/summary.json` reports counts and denominators for retained sites. `selection.csv` documents every sampled domain's inclusion or exclusion. `all_exports/` contains descriptive tables for the full original sample, and `raw/` contains the complete fresh observations. Do not combine November observations with these rows.

The source sample is the same 150 domains drawn from archived Tranco list PY2NJ; this is a new response collection using a fixed historical sampling frame. Collection aims for 40 pages per domain with the original depth, attempt, delay, and timeout limits. Keeping only sites above the threshold selects for crawlability and coverage, so results describe the retained sites rather than all 150 sampled domains or the web generally.

Reproduction from the repository root:

```sh
python3 -B -m netsec.collect --sample data/sample.csv --output data/rerun_2026-12-05/raw --pages 40 --workers 12
python3 -B -m netsec.analyze --run data/rerun_2026-12-05/raw --output data/rerun_2026-12-05/all_exports
python3 -B -m netsec.validate --run data/rerun_2026-12-05/raw --output data/rerun_2026-12-05/all_exports
python3 -B -m netsec.cohort --run data/rerun_2026-12-05/raw --output data/rerun_2026-12-05/exports_min8 --selection-output data/rerun_2026-12-05/selection.csv --min-pages 8
```

After the exports are generated, independently check the threshold, counts, raw correspondence, and CSV/JSON agreement:

```sh
PYTHONPATH=. python3 -B data/rerun_2026-12-05/verify_exports.py
```

The collect command skips already completed site files for an unchanged run. To make another fresh collection, choose a new output directory. The analysis, validation, and cohort commands work offline.
