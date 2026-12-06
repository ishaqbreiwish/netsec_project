# Report outline for the 200-site security header study

This outline follows the assigned report structure. Each paragraph slot gives a possible opening idea, the facts to develop, and a closing point. Rewrite the starters and closings in your own voice, combine related slots when needed, and add your team’s reasoning. They are prompts for writing rather than a finished paper.

The central question from the proposal stays the same: **How well does a homepage describe CSP and HSTS delivery across other sampled pages on the same website?** The added sites, systematic traversal, and page-budget comparison address the professor’s feedback. The strongest evidence is the combination of observed within-site differences and additional differences found as more pages are inspected.

## Before drafting

Use these three research questions consistently:

1. **RQ1 — Delivery and variation:** How often are CSP and HSTS delivered, and how often do sampled internal pages differ from the homepage?
2. **RQ2 — Homepage representativeness:** When a homepage has or lacks a header, how often does at least one sampled internal page show the opposite?
3. **RQ3 — Page coverage:** On the same sites, how many additional differences become visible when the sample increases from six pages to twelve and twenty?

Your defensible contribution is a reproducible, bounded measurement of 200 sites, with an explicit comparison of page budgets. It is not the discovery of a previously unknown problem, an exploit study, a browser-security audit, or a controlled historical trend study.

### Page budget

These are layout targets, including figures and tables, rather than guaranteed page counts. Use the instructor’s actual template and check the rendered document. Aim for roughly 3,000–3,600 words of prose initially, then fit the required format without shrinking fonts.

| Assigned section | Suggested pages | Main job |
| --- | ---: | --- |
| 1. Title and authors | 0.15 | Identify the study and team |
| 2. Abstract | 0.45 | Problem, method, key numbers, bounded takeaway |
| 3. Introduction | 0.80 | Motivation, questions, contributions |
| 4. Related Work / Background | 0.90 | Technical meaning and research context |
| 5. Approach | 2.10 | Reproducible collection and measurement definitions |
| 6. Findings / Results / Analysis | 2.15 | Answer the three questions with evidence |
| 7. Discussion | 0.90 | Implications, limitations, future work |
| 8. Conclusion | 0.20 | One short recap |
| 9. Acknowledgements | 0.05 | Include only when applicable |
| **Target main-paper total** | **7.80** | Leave a small layout margin |
| 10. References | Additional space allowed | Only this section may extend beyond eight pages |

Suggested visual set: **Figure 1** (selection), **Figure 3** (page-budget comparison), and **Tables 2–4** (delivery, differences, direction). Figure 2 can replace Table 3. Other tables and Figure 4 are optional; do not paste every supplied asset into the eight-page paper. Renumber the selected assets in order of appearance.

Reference identifiers [R1]–[R6] are defined in [REFERENCES.md](REFERENCES.md). All project counts below come from the final `exports_min12` dataset and are reproduced in [TABLES.md](TABLES.md) and `stats.json`.

## 1. Title and authors

**Suggested title:** Security Header Inconsistency Within Websites: Measurements Across 200 Sites

This preserves the proposal’s subject and makes the empirical scope explicit. If retaining the original subtitle “New Measurements and Comparison with Prior Work,” make clear that the comparison is methodological, not evidence of improvement or deterioration over time.

**Authors, as listed in the proposal:** Mirza Zuhayr; Muhammad Shayan Waqar; Ishaq Breiwish.

Add the affiliation, course, and any required student identifiers from your actual submission requirements. Do not invent these. No topic or concluding sentence is needed for the title block.

## 2. Abstract

Write this after Results and Discussion. Use two short paragraphs as requested by the rubric, about 180–230 words total. Avoid a miniature literature review or a detailed list of crawler settings.

### A1 — Problem and study design

**Opening idea:** “A website’s homepage may not capture how it delivers security headers on its internal pages.”

**Develop with:**

- Identify the two main headers: Content-Security-Policy and Strict-Transport-Security.
- State that the project compares the homepage with other public HTML pages on the same canonical HTTPS origin.
- Give the final scope: 200 retained sites, 3,943 eligible pages, 12–20 pages per site including the homepage.
- Mention the Tranco-based sample and December 2026 collection. Keep the full selection history for Approach.
- Name the distinction between field presence and conservatively normalized field values.

**Closing point:** “The measurements test both homepage representativeness and the effect of inspecting additional pages.”

### A2 — Main results and their meaning

**Opening idea:** “Internal pages differed from their homepages on a substantial minority of the retained sites.”

**Develop with:**

- Enforced CSP: normalized differences on **45/200 sites (22.5%)**; presence differences on **27/200 (13.5%)**.
- HSTS: normalized differences on **25/200 (12.5%)**; presence differences on **16/200 (8.0%)**.
- For the fixed 181-site subset, increasing from six to twenty pages raises detected normalized CSP differences from **24 to 42 sites**, and HSTS differences from **12 to 19**.
- Include one short scope qualifier: these are delivery differences within sampled pages, not demonstrated vulnerabilities or estimates for all websites.

**Closing point:** “The results support multi-page header measurement while leaving policy effectiveness and complete-site coverage unresolved.”

## 3. Introduction

Suggested length: three or four paragraphs. Establish why the measurement matters before describing the crawler.

### I1 — Why the problem matters

**Opening idea:** “A security-header measurement is useful only to the extent that the pages it observes represent the deployment being described.”

**Develop with:**

- Explain the common simplification being examined: inspect a homepage and describe the site using that response.
- Introduce CSP and HSTS briefly; reserve browser semantics for Background [R4, R5].
- Give an intuitive hypothetical example: the home page delivers a header, while a public documentation or blog page does not. Label it hypothetical unless using a measured example from Results.
- Explain the consequence for measurement: one response may conceal differences elsewhere, even if it is correctly recorded.

**Closing point:** “This motivates comparing the homepage with multiple pages from the same site.”

### I2 — Existing work and this project’s scope

**Opening idea:** “Prior work has already shown why within-site security-policy consistency deserves study.”

**Develop with:**

- Cite Calzavara et al. [R1] as the closest prior work.
- Position the project as a focused measurement of delivered CSP and HSTS fields, not a claim of first discovery.
- Explain the narrower objective: quantify homepage-relative delivery differences using transparent, reproducible comparisons.
- Separate header delivery from effective protection. An observed difference can have several explanations and requires further analysis before assigning security impact.

**Closing point:** “Our contribution is a documented measurement and coverage analysis under an explicit, limited crawl design.”

### I3 — Questions and design response

**Opening idea:** “We organize the study around delivery variation, homepage representativeness, and the effect of page coverage.”

**Develop with:**

- State RQ1–RQ3 above, either in prose or a compact numbered list.
- Explain why both breadth and depth matter: more sites give more deployments to inspect, while more pages expose variation within a deployment.
- State the implemented scale: 200 retained sites and 12–20 eligible pages per site, compared with the proposal’s 50–100 sites and approximately six pages per site.
- Explain that a systematic link traversal and strict origin checks address how pages are selected and whether they remain on the intended site.

**Closing point:** “The design increases both dimensions of coverage while keeping comparisons tied to clearly defined sites and pages.”

### I4 — Contributions and result preview

**Opening idea:** “The resulting dataset shows that homepage delivery does not always describe the other sampled responses.”

**Develop with:**

- Preview **45/200 normalized CSP differences** and **25/200 normalized HSTS differences**.
- List the concrete deliverables in one sentence or three short items: collector with auditable records; final CSV/JSON cohort; reproducible analysis of delivery, direction, and page budgets.
- Preview the six-to-twenty-page comparison without repeating every number in the abstract.
- State that the results are descriptive of the retained cohort.

**Closing point:** “The following sections define the sampling and comparison rules before presenting the results and their limits.”

If space is tight, merge I2 and I4. Keep the research questions and scope boundary.

## 4. Related Work / Background

Suggested structure: two compact background paragraphs followed by two related-work paragraphs. Full bibliographic entries belong in References; cite each work at the claim it supports.

### B1 — CSP delivery and interpretation

**Opening idea:** “CSP delivery must be distinguished from CSP effectiveness.”

**Develop with:**

- Explain enforced response headers, report-only headers, and HTML meta delivery as distinct channels [R4].
- Explain why the study reports the first two separately and records meta policies without counting them as response-header presence.
- Briefly describe nonces as a reason that raw strings can differ without the intended policy changing; this motivates the normalization defined in Approach.
- Cite Weichselbaum et al. [R2] for the distinction between deployed CSP and effective protection. Do not copy their historical rates into this study.

**Closing point:** “Accordingly, our CSP results describe delivered fields and textual variation rather than validated resistance to XSS.”

### B2 — HSTS delivery and browser state

**Opening idea:** “HSTS is a stored browser policy, so a response header alone does not reveal the browser’s full protection state.”

**Develop with:**

- Introduce `max-age` and `includeSubDomains` using RFC 6797 [R5].
- Explain that missing HSTS on one response does not itself erase a previously stored policy.
- Identify the unmeasured state: cached policy, ancestor-domain applicability, and preload information.
- Define the study’s narrower observation: whether the response supplies an HSTS field and whether its recorded value differs.

**Closing point:** “HSTS delivery differences therefore require a more cautious interpretation than simply labeling a page protected or unprotected.”

### B3 — Closest consistency study

**Opening idea:** “Calzavara et al. provide the closest methodological reference for studying policy inconsistencies within websites.”

**Develop with:**

- Their study uses a formal policy framework and OpenWPM, selects 15,000 sites, and explores up to 300 first-party links per identified origin [R1, Section IV.A].
- Contrast the project’s scope precisely: 200 retained sites, one canonical origin per sampled domain, 12–20 eligible pages, CSP/HSTS response delivery, and conservative textual comparisons.
- Explain that the two studies differ in sampling, page coverage, browser execution, policy definitions, and collection period.
- Do not introduce the prior study’s vulnerability or inconsistency percentages as a directly comparable baseline.
- Use the methods table in [PRIOR_WORK_COMPARISON.md](PRIOR_WORK_COMPARISON.md); connect this context to the explicit findings comparison in F8 rather than stopping at a citation.

**Closing point:** “The prior work motivates our questions, while the methodological differences prevent a direct historical comparison of rates.”

### B4 — Ranking and reproducibility

**Opening idea:** “A fixed top-site list makes the sampling frame identifiable and reproducible.”

**Develop with:**

- Briefly introduce Tranco and its research motivation [R3].
- Identify **Y82ZG** as the actual list used here [R6].
- Explain the value of preserving the list, selected domains, random seed, and file hashes.
- Distinguish reproducibility from representativeness: a stable input does not eliminate crawlability or inclusion bias.

**Closing point:** “The ranking establishes where the candidates came from; the inclusion process determines which sites support the reported results.”

## 5. Approach

This section must describe the actual completed measurement, including the early stop. Aim for the following compact subsections. Use Figure 1 to avoid narrating the selection counts repeatedly.

### M1 — Goals and operational units

**Opening idea:** “The measurement compares a site’s eligible homepage response with a bounded set of eligible internal responses.”

**Develop with:**

- State the three goals in technical terms: measure delivery; flag homepage-relative differences; compare detection under smaller page budgets.
- Define **site** for this study as one sampled domain mapped to a locked canonical HTTPS origin. This is not a complete inventory of an organization’s domains or subdomains.
- Define **page** as an eligible response at a distinct final URL. URL uniqueness is not proof of unique content.
- Define **interior page** as any retained eligible page other than the homepage.
- All page budgets include the homepage: twelve total pages means at least eleven interior pages.

**Closing point:** “These units keep each comparison within an explicit origin and prevent failed requests from counting as coverage.”

### M2 — Frozen sample and collection window

**Opening idea:** “We constructed the candidate set before collecting header outcomes.”

**Develop with:**

- Ranking: Tranco **Y82ZG**, retrieved December 5, 2026 [R6]. Preserve the downloaded archive and permanent-list provenance.
- Candidate allocation: all **100** domains ranked 1–100; **450** sampled without replacement from ranks 101–1,000; **450** from ranks 1,001–10,000.
- Sampling seed: **20261205**; total planned candidates: **1,000**.
- Revised-run window: **2026-12-06 02:00:14.887 to 02:08:25.549 UTC**, equivalent to **December 5, 2026, about 9:00–9:08 p.m. EST**. Use one timezone consistently in the paper.
- The measurements used one execution environment; geographic vantage and an IP-based location were not established in this analysis. Do not infer location from the timezone.

**Closing point:** “Freezing the candidates makes selection auditable, although it does not ensure equal inclusion in the final cohort.”

### M3 — Collection stop and final cohort

**Opening idea:** “The final cohort was selected from completed records after applying explicit coverage requirements.”

**Develop with:**

- Collection was stopped at the team’s request once sufficient sites were available; the planned 1,000-domain run was not completed.
- **855** domains had completed records. **145** had no completed record; they may include unfinished and unstarted work and are not coded as observed failures.
- A qualifying domain must have an eligible homepage and **at least 12 eligible pages** after review.
- **247** domains qualified; **608** completed domains did not.
- Retain exactly **200** using `random.Random(20261205).sample(sorted(qualifying_domains), 200)`; omit the remaining **47** qualifying sites. The cap uses domain identities and seed, not header outcomes.
- Result: **3,943 pages**. Rank-band counts are **17, 100, and 83 sites**, respectively.
- The older runs and the aborted 60-page run are excluded completely from the reported results.

**Closing point:** “The resulting sample is conditional on completed collection and adequate coverage, rather than a uniform sample of the web.”

**Visual:** Figure 1. Table 6 is optional if rank allocation needs a separate display.

### M4 — Systematic link traversal and origin boundary

**Opening idea:** “Page selection balances exploration of path sections and link depths within a locked origin.”

**Develop with:**

- Start with `https://<sampled-domain>/`. During initial canonicalization, permit only the supported apex/`www` counterpart redirects. Then lock the final origin, defined by scheme, hostname, and effective port.
- Apply the origin boundary to discovered links and redirects. Arbitrary subdomains, third-party links, and other organization-owned domains do not become eligible just because they are related.
- Extract HTML anchor links, resolve relative URLs and the HTML base URL, strip fragments, and filter query-bearing candidates, common assets, and obvious account or state-changing paths. Redirect destinations can contain queries; do not claim all query URLs were excluded.
- Frontier priority, in order: fewer attempts in the first path segment; fewer attempts at the candidate’s discovery depth; smaller depth; stable discovery sequence.
- Count traversal visits from attempted queued pages, not just successful pages. Stop expanding beyond depth **5**; cap queued candidates at **2,000**.
- Explain the motivation: reach different sections and deeper pages within a limited budget. It is a heuristic, not an experimentally proven optimal traversal or a uniform random page sample.

**Closing point:** “This strategy samples beyond immediate homepage links while keeping page choice deterministic under the recorded responses.”

Do not call the implementation pure breadth-first or depth-first search. The priority tuple is the reproducible description.

### M5 — Request behavior and limits

**Opening idea:** “The crawler uses bounded public requests and records responses without browser execution.”

**Develop with:**

- Python **3.9.6**, standard-library HTTP client; GET requests; validated TLS; public destination checks; explicit redirect handling.
- User agent: `HeaderConsistencyResearch/1.0 (public-page academic measurement; no login)`.
- Per-site target **20 eligible pages**, at most **60 page attempts**, **240-second soft time budget**, **10-second socket timeout**, **2,000,000-byte body limit**.
- **24 domain workers**; minimum **0.5-second** interval per hostname within each site client, extended for applicable robots pacing. This is not a global fixed request rate; distinct sampled domains can share infrastructure.
- No JavaScript execution, maintained login session, form submission, or deliberate challenge bypass. Stop a site on HTTP 429.
- The site time budget is soft: individual network/DNS operations may run beyond it. A required wait is not shortened to fit the remaining budget.

**Closing point:** “The resulting observations describe the responses available to this constrained crawler.”

### M6 — Eligibility, cleaning, and retained evidence

**Opening idea:** “Only successfully retrieved and reviewed HTML responses contribute to the page counts and comparisons.”

**Develop with:**

- Require a completed **2xx** response, HTML/XHTML content type, no recorded request error, no body truncation, and a distinct final URL within the site.
- Exclude pages flagged by the title-based challenge heuristic. Explain that this is an imperfect screen, not a complete bot-detection classifier.
- Review recorded final URLs and redirect chains for robots and excluded-path conditions; retain exclusion reasons in the audit material.
- Across selected sites, **4,584 page-attempt records** produced **3,943 final eligible pages**. These attempts are not a total network-request count because robots requests and redirect hops are additional operations. **Eight** rows on selected sites received post-review exclusion flags; this is not the total number of ineligible attempts.
- Retain URLs, timestamps, status, content type, parent/depth, redirects, duplicate header fields, body length/hash, and title. Full response bodies are not retained.
- Preserve ordered arrays of field values instead of silently flattening duplicate headers.

**Closing point:** “The stored records allow the comparisons to be checked while keeping unsuccessful or excluded responses outside the main denominator.”

### M7 — Metrics and normalization

**Opening idea:** “We measure field presence and two levels of textual difference separately.”

**Develop with:**

- For header (h) and response (p), let (V_h(p)) be the ordered list of recorded header values. Presence is whether this list contains a field; a delivered empty-value field still counts as present.
- **Presence mismatch:** at least one eligible interior page has a different presence state from the homepage.
- **Raw mismatch:** at least one ordered value list differs exactly from the homepage’s list.
- **Normalized mismatch:** at least one normalized list differs from the homepage’s normalized list.
- CSP normalization collapses whitespace and replaces quoted nonce-source values with one placeholder. It preserves directive order, case, hashes, URLs, and reporting destinations.
- HSTS normalization trims directive whitespace and lowercases directive names while preserving order and values. It does not model browser state.
- Report-only CSP is computed separately. Meta policies remain separate metadata. The optional HSTS validity screen is not the primary mismatch metric or a complete grammar validator.
- A site can meet multiple mismatch definitions. Presence differences are included in normalized and raw differences; do not add their counts.

**Useful compact definition:**

`mismatch_h(site) = 1 if any eligible interior signature differs from the homepage signature; otherwise 0.`

`site mismatch rate = sum of site mismatch indicators / 200.`

**Closing point:** “Normalization removes selected textual noise without claiming semantic policy equivalence.”

### M8 — Analysis and page-budget comparison

**Opening idea:** “We use site-level comparisons for representativeness and a fixed cohort for the page-budget analysis.”

**Develop with:**

- Aggregate homepage delivery over **200** homepages; aggregate page delivery over **3,943** eligible pages, including homepages. These are different weighting schemes.
- For direction, count home-present/interior-absent sites and home-absent/interior-present sites separately. Divide by home-present and home-absent sites, respectively, when reporting conditional percentages.
- Page-budget subset: the **181 sites with 20 eligible pages**. For every one of these sites, compare the first **1, 5, 6, 10, 12, and 20** eligible pages in actual collection order.
- Reuse the same sites at every budget so changes are not caused by changing the site denominator.
- Six pages corresponds to the proposed approximate coverage; twelve corresponds to the final minimum; twenty is the observed upper endpoint.
- Report exact counts and descriptive percentages. Do not treat pages as independent site observations or add population confidence intervals that imply random web-wide sampling.
- The asset builder independently recalculates every main header count and every budget flag from page records and checks them against the exports.

**Closing point:** “This comparison isolates the effect of inspecting longer observed prefixes on a fixed set of sites, without estimating coverage beyond twenty pages.”

### M9 — Brief collection-impact paragraph and immediate limitations

Use one short paragraph within Approach, approximately 70–100 words; a separate top-level Ethics section is not needed. The assignment explicitly asks for relevant ethical considerations, and automated requests create request load and retain some public metadata. Summarize the actual safeguards below without claiming zero impact, institutional approval, or that public access alone settles every ethical concern.

**Opening idea:** “The collection was designed to limit interaction and request load while preserving an auditable measurement.”

**Develop with:**

- Public HTTPS GETs only; no credentials, form submissions, exploit payloads, or access-control bypass.
- Consult robots rules, use pacing and request limits, and stop on rate limiting. The implementation combines standard-library parsing with supplemental checks; it is not a claim of complete RFC-level parser correctness.
- Explain the choice not to retain complete bodies. Metadata still includes public URLs and page titles, so do not claim that no content-derived information was retained.
- Account-path filtering is heuristic, not a guarantee that every account-related public route is identified.
- Acknowledge incomplete collection, filtering bias, static HTML limitations, and absence of browser-state measurement here. Develop their implications in Discussion rather than repeating all details.

**Closing point:** “These controls reduce collection impact, while the stated limits define what the measurements can support.”

## 6. Findings / Results / Analysis

Answer RQ1, RQ2, and RQ3 in that order. Each results paragraph should contain an observation, a number with its denominator, and a bounded interpretation. Avoid explaining unmeasured causes as facts.

### F1 — Final coverage and the analysis population

**Opening idea:** “The retained cohort contains 200 sites with substantially more page coverage than the original proposal.”

**Develop with:**

- **3,943** eligible pages across **200** sites.
- Range **12–20**, mean **19.715** (round to **19.7** in prose), median **20** pages per site.
- **181/200 sites (90.5%)** have twenty pages. The other nineteen have between twelve and nineteen pages.
- Confirm that all counts include the homepage.
- Explain the denominator change later: overall results use 200; budget results use 181.

**Closing point:** “This coverage supports both homepage-relative comparisons across all retained sites and a fixed-cohort depth comparison.”

**Evidence:** Table 7 or optional Figure 4; a short paragraph is sufficient in the main paper.

### F2 — RQ1: header delivery

**Opening idea:** “HSTS fields were delivered more frequently than enforced CSP fields in the retained responses.”

**Develop with:**

- Enforced CSP: **86/200 homepages (43.0%)**, **1,642/3,943 pages (41.6%)**.
- HSTS: **156/200 homepages (78.0%)**, **3,078/3,943 pages (78.1%)**.
- Report-only CSP: **17/200 homepages (8.5%)**, **299/3,943 pages (7.6%)**.
- Explain that similar aggregate homepage and page percentages can coexist with substantial within-site disagreement. Aggregate similarity does not establish representativeness.
- Use “header-field delivery” or “presence”; “secure sites” would overstate what was measured.

**Closing point:** “Aggregate delivery rates alone do not show whether a given homepage represents its own internal pages.”

**Evidence:** Table 2.

### F3 — RQ1: within-site variation

**Opening idea:** “Homepage-relative differences remained visible after conservative normalization.”

**Develop with:**

- Enforced CSP, out of 200 sites: **27 presence (13.5%)**, **46 raw (23.0%)**, **45 normalized (22.5%)**.
- HSTS: **16 presence (8.0%)**, **26 raw (13.0%)**, **25 normalized (12.5%)**.
- Report-only CSP: **13 presence (6.5%)**, **16 raw (8.0%)**, **16 normalized (8.0%)**.
- Normalization reduces the number of flagged sites by one for enforced CSP and one for HSTS. Do not infer that only one page pair changed under normalization or that all remaining differences are security-relevant.
- Optional detail: **18** sites have normalized CSP differences without a presence difference; the analogous HSTS count is **9**. These are sites with value-list variation and uniform presence, not the total number of sites with any value variation.

**Closing point:** “Both missing fields and changes in delivered values contribute to the observed variation.”

**Evidence:** Table 3 or Figure 2, usually not both.

### F4 — RQ2: when homepage presence overstates uniform delivery

**Opening idea:** “A header on the homepage did not guarantee delivery on every sampled internal page.”

**Develop with:**

- Among **86** homepages delivering enforced CSP, **19** sites had at least one internal page without that field: **22.1%** of home-present sites, or **9.5%** of all 200 sites.
- Among **156** homepages delivering HSTS, **11** had an internal page without it: **7.1%** of home-present sites, or **5.5%** of all sites.
- If discussing report-only CSP, the corresponding conditional count is **7/17 (41.2%)**; emphasize the small denominator and non-enforcement.
- Interpret this as overstatement of uniform field delivery if a homepage is generalized to all sampled pages. Do not call it a measured false assurance of browser security.

**Closing point:** “Homepage presence can therefore conceal delivery gaps within the sampled portion of a site.”

**Evidence:** Table 4, second column.

### F5 — RQ2: when homepage absence misses interior delivery

**Opening idea:** “Homepage absence also failed to describe all sampled internal pages.”

**Develop with:**

- Of **114** sites without an enforced CSP field on the homepage, **8** had the field on at least one internal page: **7.0%** conditionally, **4.0%** of all sites.
- Of **44** sites without homepage HSTS, **5** had it internally: **11.4%** conditionally, **2.5%** of all sites.
- Optional report-only count: **6/183 (3.3%)**.
- Explain why the conditional percentages in F4 and F5 use different denominators and should not be directly added.
- Together, the two directions account for the presence-mismatch totals: CSP **19 + 8 = 27**; HSTS **11 + 5 = 16**.

**Closing point:** “Homepage-only descriptions can miss variation in either direction.”

**Evidence:** Table 4, third column. Merge F4 and F5 if the page limit requires it.

### F6 — RQ3: what more pages reveal

**Opening idea:** “Inspecting more pages revealed differences that were absent from smaller prefixes of the same sites.”

**Develop with:**

- State the fixed denominator first: **181 sites**, each with twenty eligible pages.
- Normalized CSP at **6 / 12 / 20 pages**: **24 / 36 / 42 sites**, or **13.3% / 19.9% / 23.2%**.
- Normalized HSTS at the same budgets: **12 / 15 / 19 sites**, or **6.6% / 8.3% / 10.5%**.
- From six to twenty: **18 additional CSP sites** and **7 additional HSTS sites**. These are count increases, not eighteen and seven percentage points.
- Presence differences also increase: CSP **13 / 19 / 25**, HSTS **7 / 10 / 12**, at six/twelve/twenty pages respectively.
- Even after twelve pages, twenty pages reveal **6 additional normalized CSP sites** and **4 additional normalized HSTS sites**.
- If using a missed-share statement, define the endpoint: six pages missed **18/42 (42.9%)** of CSP differences observed by twenty pages, and **7/19 (36.8%)** of HSTS differences observed by twenty. These are not estimates of all existing differences.

**Closing point:** “The additional findings support the decision to expand page coverage, while the continued increase prevents a claim that twelve or twenty pages are exhaustive.”

**Evidence:** Figure 3 and, if needed, Table 5. This is the clearest quantitative response to the professor’s depth feedback.

### F7 — Optional concrete example

**Opening idea:** “Individual response pairs illustrate why a delivery difference needs contextual interpretation.”

**Choose one of these recorded examples:**

- **HSTS value variation:** `https://amplitude.com/` returned `max-age=63072000`; `https://amplitude.com/docs/amplitude-ai/amplitude-mcp` returned `max-age=31536000; includeSubDomains`. Both delivered the header, but the values differed. Do not label either response categorically less secure based on one changed directive.
- **CSP presence variation:** `https://poki.com/` delivered a CSP field, while `https://poki.com/blog/` did not in this crawl. This illustrates the presence metric without establishing the full CSP or browser-security state of either page.

**Develop with:** final URLs, exact recorded field values when necessary, and the specific metric the pair illustrates. These are observations from the saved collection, not claims about the sites’ present behavior. The raw pair evidence is in `difference_examples.json`; corresponding timestamps are in `pages.json`.

**Closing point:** “The examples establish differences in observed responses; explaining their cause or exploitability would require additional investigation.”

This paragraph is optional. Cut it before cutting metric definitions, denominators, or limitations.

### F8 — Comparison with published findings

**Opening idea:** “Our observations support the relevance of multi-page measurement, while the differences between study designs prevent a historical comparison of rates.”

**Develop with:**

- Use [Table 8](TABLES.md#table-8-prior-findings-and-this-study-different-metrics) and [the comparison guide](PRIOR_WORK_COMPARISON.md). The table supplies published counts, source locations, our corresponding observations, and the limits of each comparison.
- Name both definitions and denominators before discussing the CSP and within-origin HSTS rows. Our presence and normalized-text flags are not measurements of effective protection.
- Explain the qualitative agreement: header delivery on a sampled homepage can fail to describe internal pages. Avoid calculating a percentage-point change between the studies.
- State the unmeasured cross-origin scope using the third row rather than treating it as a zero result.
- Identify our strongest additional analysis: on 181 fixed sites, six-to-twenty-page expansion found 18 more normalized CSP cases and seven more normalized HSTS cases.

**Closing point:** “The comparison places our delivery measurements in the existing literature without treating differences in method as evidence of changes in security.”

**Evidence:** Table 8 with [R1] and [D1]. Aim for one compact paragraph plus the table, or two compact paragraphs without it. Keep the existing Results page budget by dropping optional F7 and avoiding repeated counts from F3/F6. This completes the proposal's literature comparison; it is not a replication or reanalysis of the prior dataset.

## 7. Discussion

Results says what the data shows. Discussion explains what follows, what does not follow, and what future work could resolve.

### D1 — Implications for measurement practice

**Opening idea:** “The findings suggest that multi-page inspection gives a more complete description of observed header delivery than a homepage check alone.”

**Develop with:**

- Connect RQ2’s two directions to the risks of treating a single response as a site-wide property.
- Connect RQ3 to the professor’s feedback: increasing depth produced additional findings on the same sites.
- Recommend reporting page coverage, traversal rules, eligibility, and the site denominator alongside inconsistency percentages.
- Do not claim that twenty pages is an optimal threshold; no coverage plateau or alternative-traversal experiment was established.

**Closing point:** “A measurement should state which pages it represents rather than imply whole-site coverage.”

### D2 — Operational implications and possible explanations

**Opening idea:** “Observed variation can identify places for configuration review, but it does not by itself identify a configuration error.”

**Develop with:**

- Offer possible causes as hypotheses: different application sections, reverse-proxy rules, deployment paths, or intentionally different page requirements. The dataset does not identify the cause.
- Suggest an operator workflow: inventory important routes; compare delivered fields against intended policies; review exceptions; test relevant browser behavior; monitor representative routes after changes.
- Explain why forcing identical CSP strings everywhere is not automatically the right remediation: intended policies and dynamic values may differ.
- Keep HSTS interpretation tied to RFC 6797 [R5]. Changes to policy delivery and browser state require separate evaluation.

**Closing point:** “The useful next step is to compare observed variation with the operator’s intended configuration and actual browser behavior.”

### D3 — Limitations and threats to validity

**Opening idea:** “The strongest limitation is that these results describe a filtered, partially completed cohort under one collection protocol.”

**Develop with these four connected limits:**

1. **Selection:** rank strata have unequal allocation; robots behavior, crawlability, the twelve-page minimum, and completion before the stop affect inclusion. Seeded selection among 247 qualifying sites does not remove those earlier biases. The 145 missing records remain unknown.
2. **Coverage:** one canonical origin; finite link frontier and depth; static HTML; excluded query candidates and account paths; no authenticated navigation. Distinct final URLs can still contain similar content. Section diversity is not a measured guarantee of functional diversity.
3. **Observation:** one short collection window and execution environment; no controlled temporal replication, geographic comparison, or user-agent/cookie experiment. Server responses can depend on context, and the challenge screen is imperfect.
4. **Interpretation:** conservative textual normalization, incomplete policy semantics, and no browser-state or exploitation tests. A difference need not be harmful; no observed difference does not establish uniformity outside the sampled pages.

**Closing point:** “These limits bound the claims to observed delivery patterns and leave broader prevalence and security impact open.”

This can be two paragraphs if necessary. Keep the selection and semantic limits even when shortening.

### D4 — Future work and the proposal’s original repeat-run idea

**Opening idea:** “A follow-up study could separate coverage effects from temporal, geographic, and browser-state effects.”

**Develop with:**

- Complete a predeclared sample and stopping rule, keeping failed and incomplete candidates explicit.
- Compare traversal strategies or use repeated randomized page orders while keeping site cohorts and page budgets matched.
- Repeat identical URLs under a fixed protocol over time, then compare browsers, geographic vantage points, and session conditions separately.
- Add browser-based CSP validation and HSTS cache/preload assessment before making claims about effective protection.
- Explain the departure from the original proposal: the final study prioritized breadth and page coverage following feedback. Earlier runs differ in protocol and sample, so they are not treated as controlled longitudinal repeats.

**Closing point:** “These extensions would help explain the observed differences and test whether they affect users’ security.”

## 8. Conclusion

### C1 — One compact closing paragraph

**Opening idea:** “This study measured homepage-relative CSP and HSTS delivery across 200 sites and 3,943 eligible pages.”

**Develop with:**

- Recap the principal finding using one pair of numbers: normalized differences on **22.5%** of sites for CSP and **12.5%** for HSTS.
- State that both directions of presence mismatch occurred and additional pages exposed further differences.
- Mention the reproducible dataset and analysis once, if useful.
- Do not introduce a new number, new citation argument, or new limitation here.

**Closing point:** “The results support multi-page measurement of header delivery, with security conclusions kept separate from observed textual differences.”

Aim for approximately 80–110 words.

## 9. Acknowledgements, if any

**Main idea:** Credit specific help that was actually received.

- You may acknowledge the professor’s feedback on scale, traversal, and citation quality if appropriate for the course.
- Include any required statement about tools or assistance accurately and according to the course’s rules.
- Do not invent funding, institutional review, operator cooperation, or responsible disclosures.
- Omit the section if there is nothing applicable and the assignment permits omission. No concluding sentence is necessary.

## 10. References / Citations

Use [REFERENCES.md](REFERENCES.md) for full author, title, venue or publisher, year, and URL information; `references.bib` is supplied for LaTeX.

| Where the claim appears | Citation |
| --- | --- |
| Prior within-site policy inconsistency work | R1: Calzavara et al., NDSS 2021 |
| Delivered CSP does not establish effective XSS protection | R2: Weichselbaum et al., ACM CCS 2016 |
| Why use a research ranking | R3: Le Pochat et al., NDSS 2019 |
| CSP enforcement, report-only, and meta delivery | R4: CSP Level 3, W3C Working Draft 2026 |
| HSTS processing and stored policy | R5: RFC 6797, 2012 |
| Exact final ranking used | R6: Tranco Y82ZG |
| This project’s data and code | D1: verified final repository commit or release when published |

Only references may go beyond eight pages. Do not move required methodology or limitations into an over-length appendix to evade the limit.

## Team drafting and final checks

Draft Approach and Results first, then Background, Introduction, Discussion, Conclusion, and Abstract. This order makes the opening claims match the actual evidence. Have someone other than the section’s writer check each number against the tables.

Before submission, verify:

- Every final-result count uses the 200-site dataset. Earlier 47-site and aborted-run results are absent.
- “12–20 pages” includes the homepage. The 181-site budget subset is distinguished from the 200-site main cohort.
- The planned 1,000 candidates are not described as 1,000 fully measured sites. The selection stop and missing records are explicit.
- Each figure/table has a caption naming the population, denominator, and metric. Every visual is discussed in the text.
- Presence, raw difference, normalized difference, and security effectiveness are not conflated.
- Every paragraph advances its section’s question rather than repeating the abstract.
- Historical comparison remains methodological. There is no unsupported claim that sites became more or less secure since prior work.
- URLs, seed, budgets, traversal priority, normalization, and inclusion rules are sufficient to reproduce the analysis from the stored records.
- The final repository citation points to a fixed commit containing the cited dataset and code, rather than only to a moving branch.
- The rendered main paper ends within eight pages, and the team can explain every method and interpretation in its own words.
