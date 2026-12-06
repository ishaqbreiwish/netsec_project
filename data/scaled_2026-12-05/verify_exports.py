import csv
import hashlib
import json
import random
from collections import Counter
from pathlib import Path
from netsec.review import apply_review

base = Path('data/scaled_2026-12-05')
raw = base / 'raw'
exports = base / 'exports_min12'
metadata = json.loads((raw / 'metadata.json').read_text())
assert metadata.get('status') == 'stopped_by_user' and metadata.get('stopped_at')
assert 'last_completed_at' not in metadata
sample = list(csv.DictReader((base/'sample.csv').open(newline='')))
raw_files = {p.stem: p for p in raw.glob('*.json') if p.name != 'metadata.json'}
assert set(raw_files) <= {s['domain'] for s in sample}
uncompleted = {s['domain'] for s in sample} - set(raw_files)
expected = {}
for domain, path in raw_files.items():
    data = apply_review(json.loads(path.read_text()))
    pages = [r for r in data['rows'] if r['eligible']]
    if data['rows'] and data['rows'][0]['eligible'] and len(pages) >= 12:
        expected[domain] = {r['final_url']: r for r in pages}
qualifying_count = len(expected)
selected = set(random.Random(20261205).sample(sorted(expected), 200))
expected = {domain: rows for domain, rows in expected.items() if domain in selected}
pages = json.loads((exports/'pages.json').read_text())
sites = json.loads((exports/'sites.json').read_text())
summary = json.loads((exports/'summary.json').read_text())
assert {s['domain'] for s in sites} == set(expected)
assert {p['domain'] for p in pages} == set(expected)
counts = Counter(p['domain'] for p in pages)
for site in sites:
    domain = site['domain']
    assert counts[domain] == len(expected[domain]) == site['eligible_pages'] >= 12
    assert site['homepage_eligible'] is True
    included = [p for p in pages if p['domain'] == domain]
    assert len({p['final_url'] for p in included}) == len(included)
    assert sum(p['is_homepage'] for p in included) == 1
    assert all(p['eligible'] is True for p in included)
    for p in included:
        original = expected[domain][p['final_url']]
        assert p['timestamp'] == original['timestamp']
        for alias, header in [('csp','content-security-policy'),('csp_report_only','content-security-policy-report-only'),('hsts','strict-transport-security')]:
            assert p[alias+'_headers'] == original['headers'][header]
    for alias in ('csp','csp_report_only','hsts'):
        assert sum(p[alias+'_present'] for p in included) == site[alias+'_pages_present']
for name in ('pages','sites','difference_examples','page_budget'):
    csv_rows = list(csv.DictReader((exports/(name+'.csv')).open(newline='')))
    json_rows = json.loads((exports/(name+'.json')).read_text())
    assert len(csv_rows) == len(json_rows)
    for c, j in zip(csv_rows, json_rows):
        for key, value in j.items():
            expected_cell = json.dumps(value, ensure_ascii=False) if isinstance(value,(dict,list)) else '' if value is None else str(value)
            assert c[key] == expected_cell, (name, key)
assert summary['retained_domains'] == len(expected) == 200
assert summary['minimum_eligible_pages'] == 12
assert all(s['eligible_pages'] <= 20 for s in sites)
assert summary['minimum_sites_requested'] == 200
assert summary['maximum_sites_requested'] == 200
assert summary['qualifying_domains_before_site_cap'] == qualifying_count
assert summary['domains_without_completed_record'] == len(uncompleted)
assert summary['completed_domain_records'] == len(raw_files)
assert summary['eligible_pages'] == summary['exported_page_rows'] == len(pages)
assert summary['excluded_domains'] + len(expected) == len(sample)
for alias in ('csp','csp_report_only','hsts'):
    h = summary['headers'][alias]
    assert h['eligible_page_denominator'] == len(pages)
    assert h['comparable_domain_denominator'] == len(sites)
    assert h['pages_present'] == sum(p[alias+'_present'] for p in pages)
curves = json.loads((exports/'page_budget.json').read_text())
full_sites = {s['domain'] for s in sites if s['eligible_pages'] == 20}
assert {r['domain'] for r in curves} == full_sites
assert len(curves) == len(full_sites) * 6 * 2
assert summary['page_budget_comparison_cohort_pages'] == 20
for domain in full_sites:
    ordered = [p for p in pages if p['domain'] == domain]
    assert ordered[0]['is_homepage']
    observed = [r for r in curves if r['domain'] == domain]
    assert {(r['page_budget'], r['header']) for r in observed} == {(b, h) for b in (1, 5, 6, 10, 12, 20) for h in ('csp', 'hsts')}
    for row in observed:
        h = row['header']
        prefix = ordered[:row['page_budget']]
        assert row['normalized_difference_detected'] == any(p[h+'_normalized'] != ordered[0][h+'_normalized'] for p in prefix)
        assert row['presence_difference_detected'] == any(p[h+'_present'] != ordered[0][h+'_present'] for p in prefix)
for relpath, digest in json.loads((exports/'input_manifest.json').read_text()).items():
    assert hashlib.sha256(Path(relpath).read_bytes()).hexdigest() == digest
for relpath, digest in metadata['source_sha256'].items():
    assert hashlib.sha256((raw/'source'/Path(relpath).name).read_bytes()).hexdigest() == digest
report = {'passed':True, 'sampled_domains':len(sample), 'retained_domains':len(sites),
          'excluded_domains':len(sample)-len(sites), 'eligible_page_rows':len(pages),
          'minimum_pages_per_retained_site':min(counts.values()) if counts else None,
          'completed_domain_records':len(raw_files), 'domains_without_completed_record':len(uncompleted),
          'qualifying_domains_before_site_cap':qualifying_count,
          'checks':['raw results are members of the planned sample; unfinished domains explicitly counted','fixed-seed selection of exactly 200 qualifying domains','threshold after review and homepage requirement',
                    'distinct final URLs and one homepage per retained site','raw header and timestamp correspondence',
                    'CSV and JSON equality','summary denominators and header counts','fixed 20-page cohort and 1/5/6/10/12/20 prefix results',
                    'raw input manifest and archived source hashes']}
(base/'cohort_validation.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
