# Data dictionary for the final 200-site study

**Use [the final exports](data/scaled_2026-12-05/exports_min12/README.md).** The page table contains 3,943 eligible pages; the site table contains 200 sites. Every site has an eligible homepage and 12–20 eligible pages total.

## Which denominator should I use?

| Measurement | Denominator |
| --- | ---: |
| Homepage delivery or overall site mismatch | 200 sites |
| Delivery across eligible pages, including homepages | 3,943 pages |
| Page-budget comparisons | The same 181 sites with 20 pages |
| Home-present/interior-absent rate | Sites whose homepage delivers that particular header |
| Home-absent/interior-present rate | Sites whose homepage lacks that particular header |

The candidate sample had 1,000 domains; 855 completed records were saved before collection stopped. Of 247 qualifying domains, 200 were selected with seed 20261205. The 145 missing completed records are unknown, not zero-page failures. See [selection.csv](data/scaled_2026-12-05/selection.csv).

## Page fields

| Fields | Meaning |
| --- | --- |
| `domain`, `rank`, `stratum` | Sampled domain, archived Tranco rank, rank band |
| `requested_url`, `final_url` | Initial URL and final response URL |
| `timestamp` | UTC page-record time; not an independent timestamp for every redirect hop |
| `attempt` | One-based page attempt within a site; robots and redirects are not additional page attempts |
| `is_homepage` | The initial page attempt, possibly ending at a canonical/localized URL |
| `parent_url`, `depth` | Link-discovery source and depth; depth is not URL path length |
| `status`, `content_type` | Final HTTP status and declared MIME type |
| `html`, `truncated`, `duplicate_final`, `challenge_suspected` | Eligibility diagnostics |
| `collector_eligible` | Original collector eligibility |
| `review_exclusions` | Array of post-collection exclusion reasons |
| `eligible` | Collector eligibility after review; true for every final page row |
| `error` | Recorded request/processing error, if any |
| `title`, `body_bytes`, `body_sha256` | Title excerpt, bytes read, body/prefix hash; full bodies were not saved |
| `redirect_chain` | Recorded redirect responses, locations, and security-header arrays |
| `meta_csp` | CSP meta-element values from initial HTML, separate from response headers |
| `csp_headers`, `csp_report_only_headers`, `hsts_headers` | Ordered lists preserving duplicate header fields |
| `*_present` | Whether at least one field was delivered |
| `*_normalized` | Conservative textual signatures, described below |
| `hsts_screen`, `hsts_max_age` | First-field syntax/value screen, not a complete RFC validator |

Eligibility requires complete, distinct-final-URL, 2xx HTML/XHTML with no recorded error, truncation, challenge flag, or review exclusion. Distinct URLs do not guarantee distinct content.

**CSV array cells are JSON.** Parse them as JSON; do not split on commas. `[]` means absent; `[""]` means a field with an empty value was delivered. JSON exports preserve the types directly. CSV booleans are written as `True`/`False`.

## Site fields

| Fields | Meaning |
| --- | --- |
| `domain`, `rank`, `stratum` | Sample identity |
| `canonical_origin` | Locked scheme, hostname, and effective port |
| `attempted_pages` | All recorded page attempts for this selected site |
| `eligible_pages` | Final eligible page count |
| `collector_eligible_pages`, `reviewed_excluded_pages` | Original eligibility and review exclusions |
| `homepage_eligible`, `comparable` | True for all 200 retained sites |
| `stop_reason`, `elapsed_seconds` | Per-site collection end reason and duration |
| `max_discovery_depth`, `path_sections` | Observed link depth and first-path-section coverage |

For each prefix `csp`, `csp_report_only`, or `hsts`:

- `*_pages_present`, `*_home_present`: delivery counts/flag.
- `*_presence_mismatch`: at least one eligible interior page differs from the homepage in field presence.
- `*_raw_mismatch`: at least one interior field-value list differs exactly.
- `*_normalized_mismatch`: at least one interior normalized list differs.
- `*_home_present_interior_absent`, `*_home_absent_interior_present`: direction of presence mismatch.
- `*_distinct_normalized_deliveries`: distinct signatures among eligible pages, including absence.

The mismatch flags overlap; do not add them. A site without observed differences is not proven uniform beyond its sampled pages.

## Normalization

CSP: collapse whitespace and replace quoted nonce-source values with a placeholder. Preserve field order, directive order, case, hashes, URLs, and reporting endpoints. Apply this separately to enforced and report-only CSP.

HSTS: trim directive whitespace and lowercase directive names, preserving order and values. The `hsts_screen` labels are `absent`, `positive_max_age`, `zero_max_age`, and `invalid_or_ambiguous`; only the first field is screened.

These are textual comparisons, not semantic equivalence or effectiveness tests. Missing HSTS on a response does not itself erase a browser's cached policy. Report-only CSP is not enforced. Meta CSP is not counted as header presence.

## Other final files

- `difference_examples`: one recorded example per site/header with a normalized difference; not every differing page pair.
- `page_budget`: one row per site/header/budget, using eligible collection-order prefixes of 1, 5, 6, 10, 12, and 20 pages. Booleans say whether any homepage-relative presence or normalized difference is detected.
- `summary.json`: aggregate counts and cohort metadata. `attempted_pages=4584` includes failed/ineligible attempts on the selected sites, not total network requests. The legacy `domains_with_40_pages` field is zero and not used for this study.
- `input_manifest.json`: hashes of the full raw input records used for selection and analysis.
- `selection.csv`: all candidates; missing record counts are blank rather than zero.

## Unfiltered and historical data

[Raw records](data/scaled_2026-12-05/raw/README.md) and [all exports](data/scaled_2026-12-05/all_exports/README.md) include excluded sites and unsuccessful attempts. Their row counts and denominators differ from the final cohort.

[Previous dictionary](docs/history/DATA_DICTIONARY.md) preserves notes for older runs. [Methodology](paper/REPORT_OUTLINE.md#5-approach) · [Sources](SOURCES.md) · [File guide](FILE_GUIDE.md).
