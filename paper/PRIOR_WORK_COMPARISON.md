# Comparing our study with prior work

**Use this for Related Work (B3) and the final Results paragraph (F8) in [the outline](REPORT_OUTLINE.md).** The proposal promises a comparison of sampling, methods, and findings, with limits on direct comparison. The material below supplies that comparison; your team writes the prose.

**Ready to paste:** [Table 8 with caption](TABLES.md#table-8-prior-findings-and-this-study-different-metrics) · [CSV](tables/t8_prior_work.csv) · [LaTeX](tables/t8_prior_work.tex) · [formatted HTML tables](tables.html). Keep the caption and metric definitions when copying. Use a table, rather than a shared-axis chart that suggests these rates measure the same thing.

## 1. Methods to compare in Related Work

Closest study: Calzavara et al., *Reining in the Web’s Inconsistencies with Site Policy*, NDSS 2021, [R1, full citation](REFERENCES.md). Source: [primary paper, Section IV.A, printed pages 5–6](https://www.dais.unive.it/~calzavara/papers/ndss21.pdf#page=5).

| Dimension | Prior study [R1] | Our completed study |
| --- | --- | --- |
| Collection | March–April 2020; Tranco PWYJ | December 2026; frozen Tranco Y82ZG |
| Scale | 15,000 selected sites; 10,878 after origin-coverage filtering | 1,000 candidates; 855 completed; 247 qualified; 200 retained by seeded cap |
| Page coverage | Up to 300 first-party links/origin; origins with fewer than five pages excluded | 12–20 eligible pages/site including homepage; 3,943 total |
| Execution | OpenWPM; fresh browser per page | Python HTTP requests; no JavaScript execution |
| Boundary | Multiple origins per site | One locked canonical origin per sampled domain |
| Normalization | Ignores order/capitalization; replaces nonces | Conservative text rules: preserve ordering; replace CSP nonces; normalize HSTS directive names |

Our final cohort is conditional on crawlability, eligibility, minimum coverage, and completion before the team stopped collection. It is not a uniform sample of the web. Our 200-site design exceeds the original project proposal's 50–100 sites and roughly six pages, but should not be presented as exceeding the prior study's scale.

## 2. Findings to compare in Results

Use **Table 8**, which keeps each study's numerator, denominator, and definition separate. Prior counts come from [R1 Tables III–V, printed pages 7–8](https://www.dais.unive.it/~calzavara/papers/ndss21.pdf#page=7); definitions are in Section III.B. Our counts are independently recomputed from the final page records by [build_assets.py](build_assets.py) and reconciled with [stats.json](stats.json).

**Interpretation to develop:** Our measurements support the relevance of checking multiple pages: CSP presence differs on 27/200 sites and HSTS presence differs on 16/200. Normalized textual differences occur on 45/200 and 25/200, respectively. These are observations of response delivery, not estimates of security failures. The comparison offers qualitative agreement that a single page can give an incomplete picture; it does not reproduce the prior paper's security classifications.

**Explain why definitions matter:** A changed reporting endpoint can produce a CSP text mismatch without proving different XSS protection. Two positive HSTS max-age values can produce a text mismatch even though both responses request HSTS activation. Conversely, a field may be present yet ineffective. We did not compute a safe-CSP classifier, complete HSTS activation semantics, cross-subdomain protection, or exploitability. An absent HSTS field also does not establish absence of cached protection; cite [R5](REFERENCES.md).

**Explain why denominators matter:** Our headline mismatch percentages divide by all 200 retained sites, including sites that never deliver the header. An adopter-conditioned denominator answers a different question. Changing that denominator alone would not align collection, policy definitions, origin coverage, or page selection.

## 3. What our study adds

The strongest project-specific evidence is the fixed-cohort page-budget comparison. On the same 181 sites, moving from six to twenty eligible pages reveals 18 additional sites with normalized CSP differences and seven additional sites with normalized HSTS differences. Use [Figure 3](FIGURES.md) and [Table 5](TABLES.md#table-5-differences-detected-at-each-page-budget). This directly tests the benefit of the expanded page coverage requested by the professor, within our recorded crawl order.

Our contribution also includes both directions of homepage presence mismatch, an explicit inclusion audit, and reproducible raw evidence and exports. Present these as the contribution of this course project; do not claim the underlying idea is new to the literature.

## 4. Claims to use and avoid

| Supported claim to explain in your words | Claim this evidence does not support |
| --- | --- |
| Multiple sampled pages revealed differences that the homepage alone could not describe. | The homepage misclassified a site's overall security. |
| The final measurement documents delivery variation in our December 2026 cohort. | The web has improved or deteriorated since the earlier study. |
| Larger observed prefixes found additional differences on the same sites. | Twenty pages finds every difference or is the optimal budget. |
| We compared published findings and methods, with explicit limits. | We replicated the prior experiment or reanalyzed its original dataset. |

To study change over time, future work would need aligned definitions and collection protocols, a documented comparable cohort, and comparable coverage. Earlier runs in this repository have different protocols and samples; they are not a controlled longitudinal baseline.

## 5. Where this fits within eight pages

- **Related Work B3:** use two or three consequential method differences from the first table.
- **Results F8:** use Table 8 or a concise comparison paragraph with both metric definitions and denominators. The table is available to paste, not mandatory if space is tight.
- **Discussion D3/D4:** explain the limits on historical inference and how a matched repeat study could address them.
- **Approach M9:** keep one short collection-impact paragraph. A separate top-level Ethics section is unnecessary; the assigned rubric asks you to address relevant ethical considerations within Approach.

Keep the full comparison guide in the repository as supporting writing material. Do not paste every paragraph into the report or expand beyond the assigned structure.
