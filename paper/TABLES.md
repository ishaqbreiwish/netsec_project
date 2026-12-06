# Tables for the report

Recommended main-paper tables: 2, 3, and 4. Use Figure 1 for selection and Figure 3 for page-budget results. Table 8 supports the promised prior-work comparison; read [the comparison guide](PRIOR_WORK_COMPARISON.md) before using it. Tables 1, 5, 6, and 7 provide optional alternatives or supporting detail. Renumber whichever items you choose.

## Table 1. Cohort construction

| Stage | Domains |
| --- | ---: |
| Planned sample | 1000 |
| Completed domain records at stop | 855 |
| No completed record at stop | 145 |
| Completed but failed inclusion criteria | 608 |
| Eligible homepage and at least 12 eligible pages | 247 |
| Qualifying sites omitted by the seeded cap | 47 |
| Final analysis cohort | 200 |

**Caption:** Selection of the final cohort from the frozen Tranco Y82ZG sample. The 855 completed records divide into 608 nonqualifying and 247 qualifying domains; the 247 divide into 200 selected and 47 omitted domains. The 145 without a completed record are not classified as crawl failures. Rows are stages and branches, not additive categories.

[CSV](tables/t1_cohort.csv) · [LaTeX](tables/t1_cohort.tex)

## Table 2. Observed header delivery

| Header | Homepages | Eligible pages |
| --- | ---: | ---: |
| Enforced CSP | 86/200 (43.0%) | 1,642/3,943 (41.6%) |
| Report-only CSP | 17/200 (8.5%) | 299/3,943 (7.6%) |
| HSTS | 156/200 (78.0%) | 3,078/3,943 (78.1%) |

**Caption:** Header-field presence among 200 homepages and 3,943 eligible HTML pages. The page denominator includes homepages and weights sites by their observed page counts. Presence does not establish policy validity or effectiveness; report-only CSP is separate from enforced CSP.

[CSV](tables/t2_delivery.csv) · [LaTeX](tables/t2_delivery.tex)

## Table 3. Within-site differences

| Header | Presence | Raw | Normalized |
| --- | ---: | ---: | ---: |
| Enforced CSP | 27/200 (13.5%) | 46/200 (23.0%) | 45/200 (22.5%) |
| Report-only CSP | 13/200 (6.5%) | 16/200 (8.0%) | 16/200 (8.0%) |
| HSTS | 16/200 (8.0%) | 26/200 (13.0%) | 25/200 (12.5%) |

**Caption:** Sites with at least one eligible interior page differing from the homepage, out of 200 sites. Presence differences concern whether a field is delivered. Raw differences compare ordered field-value lists. Normalized differences apply conservative text transformations. These metrics overlap and must not be added; normalized difference does not establish a security weakness.

[CSV](tables/t3_differences.csv) · [LaTeX](tables/t3_differences.tex)

## Table 4. Direction of presence differences

| Header | Home present; interior absent | Home absent; interior present |
| --- | ---: | ---: |
| Enforced CSP | 19/86 (22.1%) | 8/114 (7.0%) |
| Report-only CSP | 7/17 (41.2%) | 6/183 (3.3%) |
| HSTS | 11/156 (7.1%) | 5/44 (11.4%) |

**Caption:** Each numerator counts sites with at least one interior response in the stated direction. Denominators are conditional: home-present sites in the second column and home-absent sites in the third. Missing HSTS on a response does not establish absence of cached browser protection.

[CSV](tables/t4_direction.csv) · [LaTeX](tables/t4_direction.tex)

## Table 5. Differences detected at each page budget

| Pages/site | CSP presence | CSP normalized | HSTS presence | HSTS normalized |
| --- | ---: | ---: | ---: | ---: |
| 1 | 0/181 (0.0%) | 0/181 (0.0%) | 0/181 (0.0%) | 0/181 (0.0%) |
| 5 | 12/181 (6.6%) | 23/181 (12.7%) | 6/181 (3.3%) | 11/181 (6.1%) |
| 6 | 13/181 (7.2%) | 24/181 (13.3%) | 7/181 (3.9%) | 12/181 (6.6%) |
| 10 | 18/181 (9.9%) | 34/181 (18.8%) | 10/181 (5.5%) | 15/181 (8.3%) |
| 12 | 19/181 (10.5%) | 36/181 (19.9%) | 10/181 (5.5%) | 15/181 (8.3%) |
| 20 | 25/181 (13.8%) | 42/181 (23.2%) | 12/181 (6.6%) | 19/181 (10.5%) |

**Caption:** All budgets use the same 181 sites with 20 eligible pages. Each budget is a prefix of eligible collection order and includes the homepage. Counts indicate sites with any homepage-relative difference in that prefix. Twenty pages provide an observed comparison endpoint, not complete-site ground truth. One page yields zero differences by definition.

[CSV](tables/t5_page_budget.csv) · [LaTeX](tables/t5_page_budget.tex)

## Table 6. Rank allocation and retained coverage

| Tranco rank band | Planned domains | Retained domains | Eligible pages |
| --- | ---: | ---: | ---: |
| 1–100 | 100 | 17 | 337 |
| 101–1,000 | 450 | 100 | 1962 |
| 1,001–10,000 | 450 | 83 | 1644 |

**Caption:** Planned and retained rank strata. See the machine-readable band labels in stats.json. Unequal allocation and post-collection inclusion mean that the final cohort is not a uniform random sample of the web.

[CSV](tables/t6_rank.csv) · [LaTeX](tables/t6_rank.tex)

## Table 7. Eligible pages per retained site

| Eligible pages | Sites |
| --- | ---: |
| 12 | 1 |
| 13 | 0 |
| 14 | 3 |
| 15 | 1 |
| 16 | 2 |
| 17 | 2 |
| 18 | 2 |
| 19 | 8 |
| 20 | 181 |

**Caption:** Eligible page counts for the final 200 sites, including one homepage per site. There are 3,943 pages in total, with mean 19.715 and median 20. A distinct final URL defines a page; distinct content is not guaranteed.

[CSV](tables/t7_coverage.csv) · [LaTeX](tables/t7_coverage.tex)

## Table 8. Prior findings and this study: different metrics

| Topic | Calzavara et al. [R1] | This study | Comparison limit |
| --- | --- | --- | --- |
| CSP | 200/433 (46.2%) origins with at least one safe CSP have inconsistent safe-CSP use (Table III) | 27/200 (13.5%) sites: presence mismatch; 45/200 (22.5%) sites: normalized mismatch | We do not classify safe CSP; our denominator includes sites without CSP. |
| HSTS within an origin | 2,323/14,112 (16.5%) HSTS-activating origins have inconsistent activation (Table IV; positive max-age versus otherwise) | 16/200 (8.0%) sites: presence mismatch; 25/200 (12.5%) sites: normalized mismatch | We compare delivery and text across all retained sites, not activation states among adopters. |
| HSTS across a site | 4,351/5,352 (81.3%) HSTS-using sites are site-inconsistent (Table V; root/subdomain policy) | Not measured | One canonical origin per sampled domain; no cross-subdomain or preload evaluation. |

**Caption:** Contextual comparison with Calzavara et al. (NDSS 2021), Tables III–V [R1], and our final 200-site dataset [D1]. Percentages are calculated from the displayed counts and rounded to one decimal. Definitions and denominators differ: columns are not an improvement/degradation comparison. Our mismatch means at least one eligible interior page differs from the homepage. See PRIOR_WORK_COMPARISON.md for methods, source links, and interpretation.

[CSV](tables/t8_prior_work.csv) · [LaTeX](tables/t8_prior_work.tex)
