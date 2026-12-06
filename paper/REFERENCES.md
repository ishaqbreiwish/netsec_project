# References and citation guidance

Use the bracketed identifiers below while drafting, then let your citation manager number the final bibliography. The three research papers support Related Work; the standards support technical definitions; the Tranco list identifies the actual sampling source. The measurements in this project are the source of the results, not these papers.

## Research papers

**[R1]** Stefano Calzavara, Tobias Urban, Dennis Tatang, Marius Steffens, and Ben Stock. 2021. *Reining in the Web’s Inconsistencies with Site Policy*. Network and Distributed System Security Symposium (NDSS). DOI: [10.14722/ndss.2021.23091](https://doi.org/10.14722/ndss.2021.23091). [Author-hosted paper](https://www.dais.unive.it/~calzavara/papers/ndss21.pdf).

- Read Sections III and IV.A, especially printed pages 5–6.
- For the findings comparison, use Tables III–V on printed pages 7–8 and definitions in Section III.B. [Comparison guide](PRIOR_WORK_COMPARISON.md) and [Table 8](TABLES.md#table-8-prior-findings-and-this-study-different-metrics) provide the writing material.
- Relevant contribution: a formal treatment and measurement of security-policy inconsistencies, followed by the Site Policy proposal.
- Method comparison: OpenWPM; 15,000 selected sites; up to 300 first-party links per identified origin; multiple origins and policy types. Their policy definitions differ from our textual delivery metrics.
- Use it to position the project as a smaller, focused measurement. Do not claim our percentages establish a change since their study.

**[R2]** Lukas Weichselbaum, Michele Spagnuolo, Sebastian Lekies, and Artur Janc. 2016. *CSP Is Dead, Long Live CSP! On the Insecurity of Whitelists and the Future of Content Security Policy*. Proceedings of the 23rd ACM Conference on Computer and Communications Security (CCS), Vienna, Austria. [Google Research publication and bibliography](https://research.google/pubs/csp-is-dead-long-live-csp-on-the-insecurity-of-whitelists-and-the-future-of-content-security-policy/).

- Relevant contribution: evaluates weaknesses in deployed CSP policies and allowlist-based protection.
- Use it to explain why counting delivered CSP fields does not measure effective XSS protection.
- Do not apply its historical vulnerability rates to our sites. We did not perform its security evaluation.

**[R3]** Victor Le Pochat, Tom Van Goethem, Samaneh Tajalizadehkhoob, Maciej Korczyński, and Wouter Joosen. 2019. *Tranco: A Research-Oriented Top Sites Ranking Hardened Against Manipulation*. Network and Distributed System Security Symposium (NDSS). DOI: [10.14722/ndss.2019.23386](https://doi.org/10.14722/ndss.2019.23386). [Project-hosted paper](https://tranco-list.eu/assets/tranco-ndss19.pdf).

- Relevant contribution: a ranking designed for reproducible web research and resistance to ranking manipulation.
- Use it to justify a frozen, identifiable ranking as a sampling frame.
- A ranking does not make our filtered, partially completed cohort representative of the entire web.

## Technical specifications

**[R4]** Mike West and Antonio Sartori, editors. 2026. *Content Security Policy Level 3*. W3C Working Draft, 27 October 2026. [Dated specification](https://www.w3.org/TR/2026/WD-CSP3-20261027/).

- Relevant sections: 3.1–3.3 for enforcement, report-only delivery, and meta delivery; 8.1 for multiple policies; 7.1 for nonce considerations.
- Cite this as a Working Draft, not a W3C Recommendation.
- The project measures response fields and conservatively normalized text. It does not implement the specification’s complete browser processing algorithms.

**[R5]** Jeff Hodges, Collin Jackson, and Adam Barth. 2012. *HTTP Strict Transport Security (HSTS)*. RFC 6797, IETF, November 2012. DOI: [10.17487/RFC6797](https://doi.org/10.17487/RFC6797). [RFC Editor](https://www.rfc-editor.org/rfc/rfc6797).

- Relevant sections: 5.3 for stored policies, 6.1 for syntax, and 8.1 for response processing.
- Use it to distinguish delivered HSTS from browser state. Missing response fields do not themselves erase an existing policy. An explicit zero max-age has different meaning.

## Ranking and project data

**[R6]** Tranco. 2026. *Tranco list Y82ZG*. Ranking dataset, retrieved 5 December 2026, America/New_York. [Permanent list](https://tranco-list.eu/list/Y82ZG). [Permanent CSV download](https://tranco-list.eu/download/Y82ZG/1000000).

- This is the final run’s ranking, not the earlier PY2NJ list.
- The stored provenance records the archive and CSV hashes. The permanent CSV was matched to the downloaded archive during dataset preparation. The list landing page was unavailable to the paper-preparation web tool; this does not replace the local provenance check.
- Retrieval date is not a claim about the ranking’s aggregation interval.

**[D1: project data]** Mirza Zuhayr, Muhammad Shayan Waqar, and Ishaq Breiwish. 2026. *Security Header Inconsistency Within Websites: final 200-site measurement dataset*. Project data and software. Repository: [netsec_project](https://github.com/ishaqbreiwish/netsec_project). Local dataset: `data/scaled_2026-12-05/exports_min12/`.

For the submitted paper, cite a fixed GitHub commit containing these files rather than a moving branch. Use GitHub’s file history to copy the commit permalink and `input_hashes.json` to identify the asset inputs. No DOI or release identifier has been assigned.

See `references.bib` for reusable bibliography entries. Check that every bibliography item is cited in the paper and that every external claim points to the right item.
