# Project process and execution log

## Deliverable structure (updated to your data-only request)

- `README.md`: commands, dataset map, and entry point.
- `SOURCES.md`: source URLs, full citations, and their relationship to the data.
- `DATA_DICTIONARY.md`: schemas, denominators, and measurement caveats.
- `PROCESS.md`: this human-readable process record, including changes and execution decisions.
- `data/sample.csv`, `data/sample.provenance.json`, `data/ranking_top10000.csv`: frozen sample and selection provenance.
- `data/run/*.json`: raw, per-site observations, robots decisions, redirects, and failures.
- `data/exports/pages.csv`, `data/exports/sites.csv`, `data/exports/visits.csv`: analysis and visit audit tables.
- `netsec/`: sample preparation, collector, analysis, and validation code.
- `tests/`: offline regression tests for consequential measurement behavior.

## Requirements review — 2026-11-12

Read `project_scope.md`, `Network Security Proposal.md`, `feedback.md`, and the initial README. The professor prioritizes broader coverage and more pages over a second full collection, systematic page selection, staying within site boundaries, and complete citations. The proposed work is a measurement study, not an exploitation study.

## Design decisions

1. Select 150 domains from Tranco: 50 randomly selected without replacement in each of ranks 1–100, 101–1,000, and 1,001–10,000. Freeze the top 10,000 ranking frame, source archive SHA-256, and random seed 20261112. Equal allocation is deliberate; unweighted sample percentages are not estimates for the whole web.
2. Collect up to 40 successful, distinct, complete 2xx HTML pages per origin, including the homepage. Allow at most 80 page attempts, depth 5, and a 240-second per-site soft budget. Requests can overrun that soft budget by the active request/redirect/robots sequence. Use 12 site workers and at least 0.5 seconds between requests to a given hostname, with longer declared robots crawl delays honored.
3. Homepage canonicalization allows HTTPS redirects only between the sampled apex and its `www` alias. Then lock every followed page and redirect to the exact canonical HTTPS origin. Do not follow other subdomains, other domains, HTTP downgrades, nonstandard ports, or credential-bearing URLs.
4. Discover links recursively from HTML anchor elements. Prioritize less-visited first path segments, then less-visited discovery depths, then shallow depth and stable discovery order. Exclude query URLs, fragments, common assets, forms, and obvious account/state-changing paths. This balances sections and depth; it is not a uniform sample of all pages.
5. Check robots before requests; retain the decision and response text. Treat unavailable or ambiguous robots conservatively. Do not log in, submit forms, execute JavaScript, store cookies, or bypass challenges. Cap response bodies at 2 MB and exclude truncated pages from primary analysis. Validate TLS and reject DNS destinations with non-public addresses.
6. Store duplicate header fields as arrays. Separate enforced CSP, report-only CSP, and meta-delivered CSP. Analyze literal and nonce-normalized CSP differences separately. Report HSTS delivery differences without claiming that missing HSTS on one page disables previously stored browser HSTS.
7. Keep non-HTML pages, errors, denied robots, redirects out of scope, and suspected challenge pages in the audit but out of primary adoption/inconsistency denominators. Require a valid homepage and at least one valid interior page for within-origin comparison.

## Source verification and websites consulted

- Downloaded the public ranking archive from <https://tranco-list.eu/top-1m.csv.zip> and preserved the top-10,000 frame. The archive was downloaded on 2026-11-12; its underlying list date is not asserted unless separately verified.
- Read the Tranco project page: <https://tranco-list.eu/>.
- Located and read the prior paper: <https://www.dais.unive.it/~calzavara/papers/ndss21.pdf>.
- Checked the NDSS accepted-paper listing: <https://www.ndss-symposium.org/ndss2021/accepted-papers/>.
- Checked CSP semantics against <https://www.w3.org/TR/CSP3/> and HSTS against <https://www.rfc-editor.org/info/rfc6797/>.
- The paper PDF identifies NDSS 2021; a repository record has conflicting conference-year metadata, so the paper itself is used for the citation.

## Initial execution and correction

The first network command in the filesystem sandbox could not resolve external hosts. Network access was requested through the execution approval tool and granted for the ranking download and collection command. Python uses only the standard library; no package installation is needed.

The initial collection was a pilot. Inspecting early zero-page results showed that robots redirects were being conservatively rejected (for example, apple.com, microsoft.com, and wikipedia.org returned 301 for robots.txt). Updated robots handling to follow a bounded HTTPS apex/`www` redirect chain, while retaining its audit trail. This is separate from the strict page-origin rule. The pilot is preserved separately and excluded from the final analysis. It does not serve as the proposal's repeated-measurement experiment.

A compile check attempted to write Python bytecode to the macOS system cache and hit sandbox permissions. Subsequent checks use `python3 -B` or a workspace cache to avoid that side effect.

## User check-ins

The user requested this process log, a record of websites visited, and check-ins about structure. Proposed a conventional course-report structure and requested preferences through the asynchronous question tool while continuing independent implementation. Any required course template can replace the proposed structure.

## Scope update from the user

The user explicitly requested data and implementation only, with analysis and report writing reserved for the team. No final report or narrative interpretation will be created. The `data/exports/` directory contains machine-readable descriptive exports, not a written report. The user also confirmed that the sample must use a top list such as Radar or Tranco and include sources; the existing Tranco sample meets this requirement. The original ZIP is retained as `data/tranco-original.zip`.

## Verification in progress

Eleven offline regression tests passed for origin checks, apex/`www` homepage redirects, blocked cross-origin redirects, robots redirects and denial, HTML discovery, path diversity, nonce-only normalization, preservation of duplicate fields, HSTS screening, failed-site denominators, and final-URL deduplication. Final dataset validation will independently check site membership, origin confinement, page budgets, timestamps, and source hashes.

## Completed collection and post-collection review

The corrected collection completed all 150 sampled domains. It produced 2,287 page attempts and 1,803 originally eligible distinct HTML pages. An independent review identified standard-library robots matching limitations (wildcards, end anchors, and agent-group precedence). The supplied current collector now conservatively combines the original parser with the supplemental matcher before future requests and honors longer declared delays. The exact source used for the completed run remains in `data/run/collector_source.py`; its SHA-256 is recorded in metadata. No repeat collection was performed after this hardening.

Exports preserve `collector_eligible` and add `review_exclusions`. Supplemental robots decisions and final account-path review exclude 26 originally eligible rows, leaving 1,777 cleaned eligible pages. The primary data has 61 eligible homepages and 51 domains with an eligible homepage plus an eligible interior page. Thirty-five domains retain 40 cleaned eligible pages. These are coverage counts only; the team will interpret the results. Raw per-site JSON was not rewritten to conceal the original collection decisions. Descendants of reviewed pages may remain independently eligible; this sampling limitation is documented in the data dictionary.

The final integrity checks passed for all 150 result files, sample/ranking correspondence, duplicate final URLs, source archive hash, header field arrays, timestamps, page/depth/attempt caps, and origin confinement. Robots-pattern warnings remain visible in the validation output. Fourteen offline regression tests passed, including the supplemental matching and preservation of raw eligibility. An earlier regression fixture lacked a newly required count field; the fixture was corrected and the full suite passed.

## Stable ranking verification

Looked up Tranco's latest-list ID endpoint (<https://tranco-list.eu/top-1m-id>), which returned `PY2NJ`. Downloaded the permanent CSV from <https://tranco-list.eu/download/PY2NJ/1000000> and compared the entire file to the CSV decompressed from the original archive: the bytes match exactly. Added the stable list URL and CSV hash to `data/sample.provenance.json`. Preserved HTTP response headers. This verifies the list identity without relying on a changing latest URL.

## Final handoff request

The user accepted CSV and JSON and requested a ZIP as well. The handoff includes source code, raw data, cleaned descriptive exports, source citations, the process log, and a data dictionary. It includes no narrative project report or conclusions. The readable website inventory lists all 150 domains; detailed page/redirect/robots records are in the CSV audit, with the diagnostic pilot kept separately.

## Requested rerun with minimum page coverage — 2026-12-05

The user requested a fresh collection and removal of sites with fewer than approximately eight pages. We fixed the operational inclusion rule before collecting: retain a domain only if it has an eligible homepage and at least **8 distinct eligible pages total, including that homepage**, after the same post-collection review. This means at least seven eligible interior pages. Failed requests, redirects, duplicates, and excluded responses do not contribute to the threshold. The crawler continues toward its original 40-page cap rather than stopping at eight.

The rerun uses the exact original `data/sample.csv` and Tranco list PY2NJ, rather than silently replacing unsuccessful sites or drawing a newer sample. New observations live in `data/rerun_2026-12-05/raw/`; the November observations remain in `data/run/`. The final filtered CSV/JSON data goes in `data/rerun_2026-12-05/exports_min8/`. The all-site audit is separate, in `all_exports/` and `selection.csv` under the rerun directory.

Added `netsec/cohort.py` to apply the threshold after review, recompute denominators for retained domains, and output only eligible page rows from those domains. It also emits a separate selection audit for every originally sampled domain. Added regression tests for seven/eight/nine-page boundary cases, failed-attempt inflation, an excluded homepage despite enough interior pages, review reducing a site below the cutoff, empty cohorts, and preservation of raw files.

The current collector already includes the supplemental robots checks added after the November run. Before the rerun, it was updated to stop when a required request delay would exceed the remaining site budget, rather than sleeping beyond the budget or shortening that delay. Rate-limit stops are now labeled explicitly. Each new run automatically archives all measurement source modules alongside its raw data. Seventeen offline tests passed before collection began. The original page budget, depth, maximum attempts, concurrency, delay, and timeout settings are retained.

The threshold improves minimum within-site coverage, but it does not make the discarded observations inherently invalid or remove selection bias. Results from the filtered dataset describe the retained, crawlable domains. This rerun is not a controlled temporal comparison with November because collector fixes and the inclusion rule differ.

### Rerun outcome and checks

The new collection ran from 2026-12-05 19:23:05 UTC to 19:28:51 UTC and completed all 150 domains. It recorded 2,321 page attempts and 1,832 collector-eligible pages. Post-review excluded three pages, leaving 1,829 eligible pages before the site-level cutoff. No collector-eligible final pages were flagged by the supplemental robots-pattern audit in this run.

The minimum-eight rule retained **47 domains and 1,805 eligible pages**, with observed coverage ranging from **12 to 40 pages per retained domain** (mean 38.40). It excluded 103 domains; their 24 eligible pages and unsuccessful attempts remain only in the full audit data. The filtered tables contain no below-threshold domains or ineligible page rows. The summary denominators were recomputed for this retained cohort.

Independent verification passed for all 150 raw result files, membership in the frozen sample, the exact inclusion rule, distinct final URLs, one eligible homepage per retained site, raw header/timestamp correspondence, CSV/JSON equality (preserving embedded line endings), per-site and overall counts, and raw-input/source hashes. The standalone verifier is included with the rerun and can be executed offline. The original November summary was also reproduced exactly after extracting the reusable summary function.

Updated the main README to point to the filtered December CSV/JSON, kept the original collection available under its original paths, and regenerated the ZIP handoff to include the new run and selection audit.

## Expanded study: above the proposal in both dimensions — December 5, 2026

The user pointed out that the 47 qualifying sites in the minimum-eight rerun did not exceed the proposal's 50–100 sites. Before starting the expanded crawl, set the completion target to **at least 150 retained sites, each with at least 30 distinct eligible pages including an eligible homepage**, while aiming for 60 pages per site. This exceeds both the proposal's upper site count and its roughly six-page collection plan. All qualifying sites from the predefined sample are retained, even if more than 150 qualify.

Downloaded a fresh Tranco archive and retrieved permanent list ID **Y82ZG**. The complete CSV from `https://tranco-list.eu/download/Y82ZG/1000000` matches the CSV inside the downloaded archive byte for byte. Retained the archive, HTTP response headers, permanent ID, and SHA-256 evidence under `data/scaled_2026-12-05/`. The new fixed sample contains 1,000 distinct domains: all 100 in ranks 1–100, 450 sampled without replacement in ranks 101–1,000, and 450 in ranks 1,001–10,000, using seed 20261205. Counts and seed were fixed before crawling. This is unequal allocation across rank strata, not a uniform sample of the web. The directory date is the user's local date (America/New_York); UTC collection timestamps can be December 6.

Extended sample preparation to accept explicit per-stratum allocation and reject impossible allocations rather than attempting to sample more than 100 domains from the top-100 stratum. Raised the live run's page target from 40 to 60, attempt cap from 80 to 120, site time budget from 240 to 360 seconds, and independent-domain worker count from 12 to 24. Kept the five-link discovery-depth cap, same-origin rules, minimum 0.5-second per-host interval, conservative robots handling, 10-second socket timeout, and two-million-byte body cap. Increasing domain concurrency does not change each worker's per-host request interval.

Updated the analysis to generate page-budget observations at 1, 5, 10, 20, 30, 40, and 60 pages, using only sites reaching 60 eligible pages after review. Added an export gate (`--min-sites 150`) alongside the post-review `--min-pages 30` rule. The independent verifier checks both thresholds, per-site page uniqueness, homepage presence, CSV/JSON equality, raw header/timestamp correspondence, and recomputed denominators. Twenty offline tests passed before launching the expanded collection, including sample uniqueness/allocation/reproducibility, allocation overflow handling, and the 29/30-page boundary with the fixed 60-page comparison cohort.

New raw observations, full audit tables, and filtered exports are isolated under `data/scaled_2026-12-05/`. Prior runs are retained as historical evidence, and their responses are not used to fill the new dataset. The entire 1,000-domain sample is attempted; collection does not stop when the first 150 domains qualify. Header deployment is not an inclusion criterion.

### User correction: prioritize breadth with 12–20 pages per site

Before the 60-page run finished, the user clarified that 60 pages per site was excessive and that 12+ pages were sufficient. Stopped that exact collector process, confirmed its termination, and preserved its 221 completed domain records under `data/scaled_2026-12-05/raw_60page_aborted/`. Its metadata explicitly marks it aborted and explains the exclusion. It is not the final expanded dataset.

Restarted a **fresh** collection of the same predefined 1,000-domain sample with a **20-page cap**, 60-attempt cap, 240-second site budget, and 24 independent-domain workers. The final inclusion rule is an eligible homepage plus **at least 12 distinct eligible pages total after review**, including that homepage. The minimum final cohort target remains **150 qualifying sites**. These settings replace the superseded 30-minimum/60-cap plan. The 60-page response records are not truncated and reused as if they came from the revised protocol.

The page-budget comparison now uses only sites reaching the full 20 eligible pages, evaluated at the first 1, 5, 6, 10, 12, and 20 eligible pages. Including six pages provides a direct sampling-budget reference to the proposal. The independent validator checks that every retained site has **12–20** eligible pages and that at least 150 sites qualify. Twenty-one offline regression tests passed before the revised collection started, including the 11/12-page boundary and fixed 20-page comparison cohort.

### User-requested stop and exact 200-site handoff

The user said 200 sites were enough and requested stopping. Terminated the exact active 20-page collector process and confirmed its termination. At that point, 855 domain result files had been saved from the predefined 1,000-domain sample; 247 sites qualified after review. The 145 domains without completed records include any work interrupted in flight as well as domains not yet started, so they are not represented as observed zero-page failures. Raw metadata records `status=stopped_by_user` and a stop timestamp; the full planned crawl is not marked complete.

Following the user's request for only 200 sites, selected exactly 200 from the 247 qualifying domain names using `random.Random(20261205).sample(sorted(qualifying_domains), 200)`. Selection does not inspect header adoption or inconsistency results. The final page/site tables contain only these **200 sites and 3,943 eligible pages**, with **12–20 pages per site**. All counts and denominators are recalculated for that exact selection. Additional completed records remain separate audit evidence and are excluded from the main dataset and focused download.

The final selection is conditional on completion before the user-requested stop and is not a uniform random sample of the original ranking. The selection audit distinguishes low-coverage/missing-homepage sites, the 47 qualifying sites omitted by the 200-site cap, and the 145 domains without completed records. Added explicit partial-run handling to validation and export rather than changing the planned sample or claiming all 1,000 domains finished. The exported selection audit still accounts for the entire planned sample.

Twenty-two regression tests passed, including fixed-seed selection and exact site-cap behavior. Independent validation passed for exact membership of the 200-site selection, the 12–20-page range, homepages, distinct final URLs, raw headers and timestamps, CSV/JSON equality, denominator counts, page-budget results, and source/input hashes. The README and focused ZIP expose only the final 200-site data as the main deliverable.
