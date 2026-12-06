# Figures and captions

These figures are rendered from the recorded data with [Python/Matplotlib](build_assets.py). [Numeric plotting data](figures/data/README.md) and [rebuild instructions](../netsec/README.md#rebuild-graphs-tables-and-zips) are included. The PNG/SVG files below use plain spreadsheet-style colors, axes, and labels.

Use PNG for straightforward insertion into Word or Google Docs. Each PNG is exported at 350 dpi. SVG provides vector output with editable text. Keep labels readable at the final printed size; use full-width placement for Figures 1 and 3 in a two-column template. The file names are stable; renumber figures in the order you use them.

## Figure 1. Cohort selection

[PNG](figures/f1_cohort_flow.png) · [SVG](figures/f1_cohort_flow.svg)

![Figure 1](figures/f1_cohort_flow.png)

**Caption:** Selection of the 200-site analysis cohort from 1,000 frozen Tranco candidates. At the collection stop, 855 domains had completed records and 145 did not. Among completed records, 247 domains had an eligible homepage and at least 12 eligible pages. A seeded sample retained 200 of these domains, yielding 3,943 eligible pages. The 145 incomplete records are not treated as observed failures, and the 47 sites omitted by the cap still met the coverage criterion.

Place in Approach after sampling and inclusion criteria. This is the compact alternative to Table 1.

## Figure 2. Within-site differences

[PNG](figures/f2_header_differences.png) · [SVG](figures/f2_header_differences.svg)

![Figure 2](figures/f2_header_differences.png)

**Caption:** Sites with at least one sampled interior response differing from the homepage, among 200 retained sites. Presence, raw field-value, and conservatively normalized comparisons are shown separately. Categories overlap: presence differences also count as normalized and raw differences. Report-only CSP is not an enforced policy. Counts describe observed response delivery, not confirmed vulnerabilities.

Place in Results as an alternative to Table 3. Including both usually duplicates evidence unnecessarily.

## Figure 3. Effect of inspecting more pages

[PNG](figures/f3_page_budget.png) · [SVG](figures/f3_page_budget.svg)

![Figure 3](figures/f3_page_budget.png)

**Caption:** Homepage-relative differences detected as eligible page coverage increases for the same 181 sites with 20 observed pages. Each point uses a prefix of the actual eligible-page collection order, including the homepage. At six versus twenty pages, normalized CSP differences are observed on 24 versus 42 sites, and normalized HSTS differences on 12 versus 19. Connecting lines guide the eye; intermediate budgets are not estimated. Twenty pages are an observed endpoint, not exhaustive site coverage.

Place in Results after defining the fixed cohort. This is the main figure addressing the professor’s request for more pages. All percentages associated with this figure use 181 as their denominator, not 200.

## Figure 4. Coverage distribution, optional

[PNG](figures/f4_page_coverage.png) · [SVG](figures/f4_page_coverage.svg)

![Figure 4](figures/f4_page_coverage.png)

**Caption:** Distribution of eligible pages per retained site. Every one of the 200 sites has an eligible homepage and at least 12 distinct eligible final URLs. Of these sites, 181 have 20 pages. The 3,943 pages give a mean of 19.715 and median of 20 pages per site. Distinct URLs need not have distinct content.

Use only if space permits. The range, mean, and fixed-cohort size can instead be stated in one Results paragraph.
