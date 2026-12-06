# Every file you might need

**For most of the writing, you only need the first four files below.** All paths are relative to this repository. Locally, the repository is `/Users/ishaqbreiwish/Documents/netsec_project`.

## Read these first

| Order | File | Why read it? |
| --- | --- | --- |
| 1 | [paper/REPORT_OUTLINE.md](paper/REPORT_OUTLINE.md) | What to write in each paragraph, including evidence and closing points |
| 2 | [paper/TABLES.md](paper/TABLES.md) | Ready-to-copy tables and captions |
| 3 | [paper/FIGURES.md](paper/FIGURES.md) | Graph previews, downloads, and captions |
| 4 | [paper/REFERENCES.md](paper/REFERENCES.md) | Full citations and what each source supports |

## Other Markdown files worth knowing about

| File | What it answers |
| --- | --- |
| [README.md](README.md) | Where do I start? |
| [paper/README.md](paper/README.md) | What is in the paper folder? |
| [Network Security Proposal.md](Network%20Security%20Proposal.md) | What did we propose? |
| [feedback.md](feedback.md) | What did the professor ask us to improve? |
| [project_scope.md](project_scope.md) | What is the assignment's project scope? |
| [DATA_DICTIONARY.md](DATA_DICTIONARY.md) | What do the columns and metrics mean? |
| [SOURCES.md](SOURCES.md) | Which ranking and evidence support the final study? |
| [PROCESS.md](PROCESS.md) | Where is the methodology and collection history? |
| [paper/PROCESS.md](paper/PROCESS.md) | How were figures/tables prepared, and which research websites were consulted? |
| [data/scaled_2026-12-05/WEBSITES.md](data/scaled_2026-12-05/WEBSITES.md) | Which exact 200 sites are in the final results? |
| [data/scaled_2026-12-05/README.md](data/scaled_2026-12-05/README.md) | Where are the sample and collection audit files? |
| [data/scaled_2026-12-05/exports_min12/README.md](data/scaled_2026-12-05/exports_min12/README.md) | Which final CSV/JSON should I open? |
| [netsec/README.md](netsec/README.md) | How do I verify or reproduce the results? |

Folder navigation only: [data/README.md](data/README.md), [raw/README.md](data/scaled_2026-12-05/raw/README.md), [all_exports/README.md](data/scaled_2026-12-05/all_exports/README.md), [artifacts/README.md](artifacts/README.md), [figures/README.md](paper/figures/README.md), [tables/README.md](paper/tables/README.md), and [WEBSITES.md](WEBSITES.md). You do not need to read these end to end.

## Final data — use this for analysis

All files in this table live under **`data/scaled_2026-12-05/exports_min12/`**.

| Data | CSV | JSON |
| --- | --- | --- |
| 200 site summaries | [sites.csv](data/scaled_2026-12-05/exports_min12/sites.csv) | [sites.json](data/scaled_2026-12-05/exports_min12/sites.json) |
| 3,943 eligible pages | [pages.csv](data/scaled_2026-12-05/exports_min12/pages.csv) | [pages.json](data/scaled_2026-12-05/exports_min12/pages.json) |
| Recorded difference examples | [difference_examples.csv](data/scaled_2026-12-05/exports_min12/difference_examples.csv) | [difference_examples.json](data/scaled_2026-12-05/exports_min12/difference_examples.json) |
| Page-count comparisons on 181 sites | [page_budget.csv](data/scaled_2026-12-05/exports_min12/page_budget.csv) | [page_budget.json](data/scaled_2026-12-05/exports_min12/page_budget.json) |

[summary.json](data/scaled_2026-12-05/exports_min12/summary.json) contains headline counts and denominators. [input_manifest.json](data/scaled_2026-12-05/exports_min12/input_manifest.json) identifies the full raw inputs by hash.

## Graphs, tables, and references

| Graph | Paste into a document | Vector/editable version |
| --- | --- | --- |
| 1. Selection of the 200 sites | [PNG](paper/figures/f1_cohort_flow.png) | [SVG](paper/figures/f1_cohort_flow.svg) |
| 2. Header differences | [PNG](paper/figures/f2_header_differences.png) | [SVG](paper/figures/f2_header_differences.svg) |
| 3. Effect of more pages | [PNG](paper/figures/f3_page_budget.png) | [SVG](paper/figures/f3_page_budget.svg) |
| 4. Page counts, optional | [PNG](paper/figures/f4_page_coverage.png) | [SVG](paper/figures/f4_page_coverage.svg) |

Captions are in [FIGURES.md](paper/FIGURES.md). [contact_sheet.png](paper/figures/contact_sheet.png) previews all four.

| Table | CSV | LaTeX |
| --- | --- | --- |
| 1. Cohort selection | [CSV](paper/tables/t1_cohort.csv) | [TEX](paper/tables/t1_cohort.tex) |
| 2. Header delivery | [CSV](paper/tables/t2_delivery.csv) | [TEX](paper/tables/t2_delivery.tex) |
| 3. Header differences | [CSV](paper/tables/t3_differences.csv) | [TEX](paper/tables/t3_differences.tex) |
| 4. Direction of differences | [CSV](paper/tables/t4_direction.csv) | [TEX](paper/tables/t4_direction.tex) |
| 5. Page-count comparisons | [CSV](paper/tables/t5_page_budget.csv) | [TEX](paper/tables/t5_page_budget.tex) |
| 6. Rank bands | [CSV](paper/tables/t6_rank.csv) | [TEX](paper/tables/t6_rank.tex) |
| 7. Page coverage | [CSV](paper/tables/t7_coverage.csv) | [TEX](paper/tables/t7_coverage.tex) |

- [paper/tables.html](paper/tables.html): download and open in a browser to copy formatted tables.
- [paper/references.bib](paper/references.bib): bibliography for LaTeX.
- [paper/stats.json](paper/stats.json): exact aggregates behind the visuals.
- [paper/validation.json](paper/validation.json): numerical asset checks.
- [paper/input_hashes.json](paper/input_hashes.json): source files used for the assets.

## Unfiltered evidence and sampling — for verification

All items below live under **`data/scaled_2026-12-05/`**. They are supporting evidence, not extra sites to add to the final results.

| File or folder | Purpose |
| --- | --- |
| [raw/](data/scaled_2026-12-05/raw/README.md) | 855 completed domain records; each domain JSON preserves successful and unsuccessful attempts |
| [raw/metadata.json](data/scaled_2026-12-05/raw/metadata.json) | Exact run settings, timestamps, and stopped status |
| [raw/source/](data/scaled_2026-12-05/raw/source/) | Code snapshot used during collection |
| [all_exports/](data/scaled_2026-12-05/all_exports/README.md) | All completed records, visit audit, and collection checks |
| [selection.csv](data/scaled_2026-12-05/selection.csv) | All 1,000 candidate decisions, including 145 without completed records |
| [sample.csv](data/scaled_2026-12-05/sample.csv) | Frozen candidate sample and ranks |
| [sample.provenance.json](data/scaled_2026-12-05/sample.provenance.json) | Ranking identification, seed, allocation, and hashes |
| [ranking_top10000.csv](data/scaled_2026-12-05/ranking_top10000.csv) | Sampling frame |
| [tranco-original.zip](data/scaled_2026-12-05/tranco-original.zip) | Archived source ranking |
| [tranco-list-id.txt](data/scaled_2026-12-05/tranco-list-id.txt) | Permanent list ID |
| [ranking-response-headers.txt](data/scaled_2026-12-05/ranking-response-headers.txt) and [permanent-ranking-response-headers.txt](data/scaled_2026-12-05/permanent-ranking-response-headers.txt) | Ranking download provenance |
| [cohort_validation.json](data/scaled_2026-12-05/cohort_validation.json) | Independent final-cohort verification |

## Code — only if reproducing or checking the implementation

| File | Role |
| --- | --- |
| [netsec/prepare.py](netsec/prepare.py) | Sampling |
| [netsec/collect.py](netsec/collect.py) | Public-page crawler |
| [netsec/robots.py](netsec/robots.py) | Supplemental robots checks |
| [netsec/review.py](netsec/review.py) | Post-collection eligibility review |
| [netsec/analyze.py](netsec/analyze.py) | Metrics and exports |
| [netsec/cohort.py](netsec/cohort.py) | Minimum-page rule and exact 200-site selection |
| [netsec/validate.py](netsec/validate.py) | Collection validation |
| [netsec/inventory.py](netsec/inventory.py) | Website inventory generation |
| [data/scaled_2026-12-05/verify_exports.py](data/scaled_2026-12-05/verify_exports.py) | Independent final-export checks |
| [paper/build_assets.py](paper/build_assets.py) | Rebuild graphs and tables |
| [scripts/package_deliverables.py](scripts/package_deliverables.py) | Build the two current ZIPs and checksums |
| [tests/](tests/) | Measurement, sampling, and cohort tests |

`netsec/package.py` is the older broad handoff packager. Use the current packaging script above for the final deliverables. `netsec/__init__.py` is package scaffolding.

## ZIP downloads

- **[Paper ZIP](artifacts/netsec-paper-materials.zip)**: writing materials and visuals.
- **[200-site data ZIP](artifacts/netsec-200-sites.zip)**: final results and selected-site raw evidence.
- [Checksums](artifacts/SHA256SUMS).

The old `artifacts/netsec-data-handoff.zip` and files described in [historical documentation](docs/history/README.md) are not the final dataset. You can ignore them while writing the paper.
