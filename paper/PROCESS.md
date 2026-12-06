# Paper material preparation process

Prepared for the team's report-writing stage, December 5, 2026 (America/New_York). This log describes preparation of the outline and assets, not a new measurement run. No sampled websites were recrawled for these paper materials.

## Scope and structure

The requested output is a detailed writing scaffold, figures, tables, and source information. The team will write the report prose. The outline follows the ten assigned sections and budgets 7.8 pages for the main paper, including visuals. Only References may extend beyond eight pages.

The proposal and `feedback.md` were reread. The outline preserves homepage representativeness as the main question and uses the increased site/page coverage, systematic traversal, same-origin boundary, and full citations to address the professor's feedback. An asynchronous structure check was sent to the user; they preferred whichever emphasis best matched the proposal and feedback. That preference is reflected in the final structure.

## Local evidence inspected

- `Network Security Proposal.md` and `feedback.md`: objectives, original scale, author names, and professor's suggestions.
- `netsec/collect.py`: request behavior, origin restrictions, traversal priority, limits, eligibility, and recorded fields.
- `netsec/analyze.py`: field-presence rules, normalization, metrics, and budget prefixes.
- `netsec/cohort.py`: minimum coverage, seeded cap, and treatment of incomplete records.
- `data/scaled_2026-12-05/raw/metadata.json`: exact collection settings, runtime, start and stop times, and stopped-run status.
- `data/scaled_2026-12-05/selection.csv`: all 1,000 candidate inclusion decisions, with 145 incomplete records distinguished from observed failures.
- `exports_min12/pages.json`, `sites.json`, `summary.json`, `page_budget.json`, and `difference_examples.json`: final-cohort results.
- The stored sample and ranking provenance. The local hashes of these inputs are recorded in `input_hashes.json`.

The 200 sampled websites are listed in `data/scaled_2026-12-05/WEBSITES.md`; individual collected URLs and timestamps are in the page records and raw evidence. That measurement inventory is separate from the literature websites below.

## Websites consulted for the paper

Primary research and specifications were used for substantive claims. Search-result timestamps were not treated as publication years.

| Website or document | Purpose | Outcome |
| --- | --- | --- |
| https://www.dais.unive.it/~calzavara/papers/ndss21.pdf | Closest prior work; authors, publication, scope, Section IV.A collection method | Read paper and relevant method passages |
| https://notify.cispa.uni-saarland.de/papers/calzavara2021reining.pdf | Author/institution copy of the same paper | Search result corroborated method location; same work, not a separate study |
| https://tranco-list.eu/assets/tranco-ndss19.pdf | Tranco paper and bibliography | Read primary paper |
| https://www.ndss-symposium.org/wp-content/uploads/2019/02/ndss2019_01B-3_LePochat_paper.pdf | Conference-hosted Tranco paper | Located in search; same underlying work |
| https://research.google.com/pubs/pub45542.html | CSP paper metadata and claim boundary | Opened; redirects to Google Research URL below |
| https://research.google/pubs/csp-is-dead-long-live-csp-on-the-insecurity-of-whitelists-and-the-future-of-content-security-policy/ | Author list, title, venue, year, and research summary | Read publication page |
| https://research.google.com/pubs/archive/45542.pdf | Direct CSP paper | Direct open failed in an earlier lookup; search exposed the first-page text; publication page used for bibliographic confirmation |
| https://www.sigsac.org/ccs/CCS2016/accepted-papers/ | Official CCS 2016 paper listing | Search result corroborated author/venue information |
| https://www.w3.org/TR/CSP3/ | CSP delivery definitions | Read; then pinned the dated draft below |
| https://www.w3.org/TR/2026/WD-CSP3-20261027/ | Fixed CSP specification citation, report-only and meta behavior | Read relevant sections; labeled a Working Draft |
| https://www.rfc-editor.org/rfc/rfc6797 | HSTS storage and response processing | Read RFC Editor content; tool redirects to its RFC information page |
| https://tranco-list.eu/list/Y82ZG | Exact ranking landing page | Unavailable to the paper-preparation web tool; local preparation provenance retains permanent-list identification |
| https://tranco-list.eu/download/Y82ZG/1000000 | Exact ranking file | Already verified during dataset preparation against the archived CSV; no new download for this task |

Searches included combinations of the prior paper's title and “300”, and the CSP paper's title, Google Research, and “2016”. Search results from unrelated summaries and video pages were not used as evidence. No copied abstract or long quotation was included in the writing scaffold.

## Computation and asset production

1. Read the final JSON exports as typed records. Keep the 200-site main cohort separate from the 181-site page-budget subset.
2. Independently recompute presence, raw mismatch, normalized mismatch, and both mismatch directions directly from each site's page-header arrays. Reconcile all counts with `summary.json`.
3. Recompute every page-budget flag using eligible pages in attempt order at budgets 1, 5, 6, 10, 12, and 20. Require the same 181 domains and a unique row per domain/header/budget.
4. Verify cohort size, URL uniqueness within sites, an eligible homepage per site, 12–20 pages per site, and the selection-audit counts.
5. Generate seven tables in Markdown, CSV, HTML, and LaTeX, preserving explicit denominators. Export exact aggregates in JSON.
6. Generate four scientific figures using Matplotlib: cohort selection, header differences, page-budget comparison, and optional coverage distribution. Export each at 350 dpi PNG and vector SVG.
7. Inspect all four rendered figures on a contact sheet for labels, clipping, axes, legends, and consistency with the source counts. Captions are in `FIGURES.md`.
8. Write a paragraph-level outline and references. Check the outline against the code, final counts, instructor structure, and proposal feedback.

The bundled Python runtime did not contain Matplotlib, so Matplotlib and Pillow were installed into `/tmp/netsec-paper-python`, leaving repository dependencies unchanged. The build command used the bundled Python executable with that directory on `PYTHONPATH`. Runtime versions are recorded in `validation.json`. The portable regeneration instructions are in `README.md`.

## Interpretation checks

- The 1,000 planned candidates are not reported as completed measurements.
- The 145 missing completed records are not labeled zero-page failures.
- The 47 extra qualifying sites and all earlier collections are absent from the final results.
- The page-budget comparison is descriptive and conditioned on twenty-page coverage. It does not establish whole-site recall or an optimal stopping threshold.
- Report-only CSP, field presence, normalized text, and effective protection remain distinct.
- Missing HSTS delivery is not equated with absence of cached browser protection.
- No historical improvement/deterioration claim is made from incompatible runs or prior studies.
- No browser exploit evaluation, randomized traversal experiment, or controlled repeat measurement is claimed.

## Delivery status

### Prior-work comparison and ethics guidance

At the team's request, added `PRIOR_WORK_COMPARISON.md`, Table 8 in Markdown/HTML/CSV/LaTeX, and Results paragraph F8 in the outline. Revisited the author-hosted primary paper at https://www.dais.unive.it/~calzavara/papers/ndss21.pdf: Section IV.A for methods, Section III.B for definitions, and Tables III–V on printed pages 7–8 for published counts. The web tool's PDF screenshot requests failed; the comparisons use the parsed table text, checked against the surrounding Results paragraphs. No additional measurement sites were visited.

Published counts are explicitly separate from our observations in `build_assets.py`. Rates in Table 8 are computed from the published numerators and denominators with one-decimal rounding. Our side is drawn from the existing independently checked aggregates. The comparison does not rerun the prior authors' code, access their original dataset, classify safe CSP, or estimate change over time. Qualitative agreement is our interpretation, with differing metrics and cohort selection stated next to the numbers.

The assigned rubric places relevant ethical considerations within Approach. M9 now recommends a short collection-impact paragraph, not an additional top-level section. It covers actual request limits, robots handling, limited interaction, metadata retention, and residual limitations. No institutional approval or zero-impact claim was added. The report remains a writing outline for the team, not completed prose.

The figure styling was subsequently simplified at the team's request: ordinary blue/red/yellow series, plain axes and labels, and a gray/white selection diagram. All four PNG/SVG pairs were regenerated with Python/Matplotlib under their original filenames. Numeric plotting CSVs were added in `figures/data/`. Aggregate results and measurement input hashes were checked against the published version and did not change. Each rendered figure was visually reviewed before the updated paper ZIP was packaged.

The outline and assets live under `paper/`, with downloadable ZIPs under `artifacts/`. They are writing support, not a completed report. The repository publication includes the final 200-site exports and separately labeled full collection audit. Cite the commit containing these files in the submitted paper. The cleanup preserves older records in place, moves previous root documentation into `docs/history/`, and excludes the abandoned 60-page expansion from publication.
