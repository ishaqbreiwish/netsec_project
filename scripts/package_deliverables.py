"""Build the final data-only and paper ZIPs without collecting or changing data."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data/scaled_2026-12-05'
OUT = ROOT / 'artifacts'
OUT.mkdir(exist_ok=True)
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--paper-only', action='store_true', help='Refresh paper materials without rewriting the measurement ZIP')
args = parser.parse_args()


def package(name, members):
    path = OUT / name
    hashes = {arc: hashlib.sha256(content).hexdigest() for arc, content in members.items()}
    members['FILE_HASHES.json'] = (json.dumps(hashes, indent=2) + '\n').encode()
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for arc, content in sorted(members.items()):
            archive.writestr(arc, content)
    with zipfile.ZipFile(path) as archive:
        assert archive.testzip() is None
        assert len(archive.namelist()) == len(members)
        for arc, digest in hashes.items():
            assert hashlib.sha256(archive.read(arc)).hexdigest() == digest
    print(f'{name}: verified {len(members)} files, {path.stat().st_size:,} bytes')


sites = json.loads((DATA / 'exports_min12/sites.json').read_text())
pages = json.loads((DATA / 'exports_min12/pages.json').read_text())
selected = {s['domain'] for s in sites}
assert len(sites) == len(selected) == 200
assert len(pages) == 3943 and {p['domain'] for p in pages} == selected
assert all(12 <= s['eligible_pages'] <= 20 and s['homepage_eligible'] for s in sites)

data_members = {}
for path in sorted((DATA / 'exports_min12').iterdir()):
    if path.suffix in ('.csv', '.json') and path.name != 'input_manifest.json':
        data_members['results/' + path.name] = path.read_bytes()
for domain in sorted(selected):
    path = DATA / 'raw' / (domain + '.json')
    assert json.loads(path.read_text())['site']['domain'] == domain
    data_members['raw/' + path.name] = path.read_bytes()
data_members['raw/metadata.json'] = (DATA / 'raw/metadata.json').read_bytes()
for path in sorted((DATA / 'raw/source').glob('*.py')):
    data_members['raw/source/' + path.name] = path.read_bytes()
data_members['WEBSITES.md'] = (DATA / 'WEBSITES.md').read_bytes()
data_members['DATA_DICTIONARY.md'] = (ROOT / 'DATA_DICTIONARY.md').read_bytes()
data_members['README.md'] = b'''# Final 200-site data

Start with results/sites.csv (one row per site) or results/pages.csv (one row per eligible page). JSON equivalents and summary.json are included. There are exactly 200 sites and 3,943 eligible pages, with 12-20 pages per site including the homepage.

page_budget files use the fixed subset of 181 sites with twenty pages. The raw folder contains only these 200 selected domains' unfiltered records, plus original run metadata and collection-time code. Ineligible attempts remain in raw evidence, not in results/pages.csv.

The complete candidate-selection audit (1,000 candidates and 855 completed records) is in the repository, not this focused ZIP. Run metadata describes that full collection. Use FILE_HASHES.json to verify this ZIP; full-sample verification requires the repository.

Repository: https://github.com/ishaqbreiwish/netsec_project
Data documentation: https://github.com/ishaqbreiwish/netsec_project/tree/main/data/scaled_2026-12-05
Column definitions: DATA_DICTIONARY.md (repository-relative links there refer to the full repository).
'''
assert len([k for k in data_members if k.startswith('raw/') and k.endswith('.json') and k != 'raw/metadata.json']) == 200
if not args.paper_only:
    package('netsec-200-sites.zip', data_members)

paper_members = {str(path.relative_to(ROOT)): path.read_bytes() for path in sorted((ROOT / 'paper').rglob('*'))
                 if path.is_file() and '__pycache__' not in path.parts and path.name != '.DS_Store'}
paper_members['README.md'] = b'''# Paper materials

Start with paper/REPORT_OUTLINE.md. Use paper/FIGURES.md and paper/TABLES.md for visuals and captions. Full references are in paper/REFERENCES.md. The team writes the report prose.

All files inside paper/ are included. Links to data and other repository folders require the full repository at https://github.com/ishaqbreiwish/netsec_project . Download the separate netsec-200-sites.zip for final measurement data.
'''
package('netsec-paper-materials.zip', paper_members)
(OUT / 'SHA256SUMS').write_text(''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n' for p in sorted(OUT.glob('*.zip'))))
