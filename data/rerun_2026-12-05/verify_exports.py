import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
from netsec.review import apply_review

base = Path('data/rerun_2026-12-05')
raw = base / 'raw'
exports = base / 'exports_min8'
metadata = json.loads((raw / 'metadata.json').read_text())
assert 'last_completed_at' in metadata
sample = list(csv.DictReader(Path('data/sample.csv').open()))
raw_files = {p.stem: p for p in raw.glob('*.json') if p.name != 'metadata.json'}
assert set(raw_files) == {s['domain'] for s in sample}
expected = {}
for domain, path in raw_files.items():
    data = apply_review(json.loads(path.read_text()))
    pages = [r for r in data['rows'] if r['eligible']]
    if data['rows'] and data['rows'][0]['eligible'] and len(pages) >= 8:
        expected[domain] = {r['final_url']: r for r in pages}
pages = json.loads((exports/'pages.json').read_text())
sites = json.loads((exports/'sites.json').read_text())
summary = json.loads((exports/'summary.json').read_text())
assert {s['domain'] for s in sites} == set(expected)
assert {p['domain'] for p in pages} == set(expected)
counts = Counter(p['domain'] for p in pages)
for site in sites:
    domain = site['domain']
    assert counts[domain] == len(expected[domain]) == site['eligible_pages'] >= 8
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
assert summary['retained_domains'] == len(expected)
assert summary['eligible_pages'] == summary['exported_page_rows'] == len(pages)
assert summary['excluded_domains'] + len(expected) == len(sample)
for alias in ('csp','csp_report_only','hsts'):
    h = summary['headers'][alias]
    assert h['eligible_page_denominator'] == len(pages)
    assert h['comparable_domain_denominator'] == len(sites)
    assert h['pages_present'] == sum(p[alias+'_present'] for p in pages)
for relpath, digest in json.loads((exports/'input_manifest.json').read_text()).items():
    assert hashlib.sha256(Path(relpath).read_bytes()).hexdigest() == digest
for relpath, digest in metadata['source_sha256'].items():
    assert hashlib.sha256((raw/'source'/Path(relpath).name).read_bytes()).hexdigest() == digest
report = {'passed':True, 'sampled_domains':len(sample), 'retained_domains':len(sites),
          'excluded_domains':len(sample)-len(sites), 'eligible_page_rows':len(pages),
          'minimum_pages_per_retained_site':min(counts.values()) if counts else None,
          'checks':['all sample members have raw results','threshold after review and homepage requirement',
                    'distinct final URLs and one homepage per retained site','raw header and timestamp correspondence',
                    'CSV and JSON equality','summary denominators and header counts',
                    'raw input manifest and archived source hashes']}
(base/'cohort_validation.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
