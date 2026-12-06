"""Rebuild report tables and scientific figures from the final 200-site exports.

Offline: python3 paper/build_assets.py (requires matplotlib and Pillow).
Checks recompute all main metrics and every page-budget row from page records.
No network requests and no changes to measurements.
"""
import csv
import hashlib
import html
import json
import os
from collections import Counter, defaultdict
from pathlib import Path
import re
import statistics

os.environ.setdefault('MPLCONFIGDIR', '/tmp/netsec-paper-mpl')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from PIL import Image, ImageOps, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'paper'
DATA = ROOT / 'data/scaled_2026-12-05'
EXPORTS = DATA / 'exports_min12'
for folder in ('figures', 'tables'):
    (OUT / folder).mkdir(exist_ok=True)

def read(name):
    return json.loads((EXPORTS / name).read_text())

sites, pages, summary = read('sites.json'), read('pages.json'), read('summary.json')
budget, examples = read('page_budget.json'), read('difference_examples.json')
groups = defaultdict(list)
for page in pages:
    groups[page['domain']].append(page)
assert len(sites) == len(groups) == 200 and len(pages) == 3943
assert len({s['domain'] for s in sites}) == 200
assert all(p['eligible'] and not p['error'] and not p['truncated'] for p in pages)
assert all(12 <= len(g) <= 20 and len({p['final_url'] for p in g}) == len(g) for g in groups.values())
assert all(sum(p['is_homepage'] for p in g) == 1 for g in groups.values())

def normalize(values, header):
    if header != 'hsts':
        return tuple(' '.join(re.sub(r"'nonce-[^'\s]+'", "'nonce-<redacted>'", v, flags=re.I).split()) for v in values)
    result = []
    for v in values:
        parts = []
        for item in v.split(';'):
            name, sep, value = item.strip().partition('=')
            parts.append(name.lower() + sep + value.strip())
        result.append(';'.join(parts))
    return tuple(result)

headers = {'csp': 'Enforced CSP', 'csp_report_only': 'Report-only CSP', 'hsts': 'HSTS'}
counts = {}
for h in headers:
    counts[h] = Counter()
    for domain, group in groups.items():
        home = next(p for p in group if p['is_homepage'])
        interior = [p for p in group if not p['is_homepage']]
        hv = home[h + '_headers']
        c = counts[h]
        c['pages_present'] += sum(bool(p[h + '_headers']) for p in group)
        c['homepages_present'] += bool(hv)
        c['presence_mismatch'] += any(bool(p[h + '_headers']) != bool(hv) for p in interior)
        c['raw_mismatch'] += any(p[h + '_headers'] != hv for p in interior)
        c['normalized_mismatch'] += any(normalize(p[h + '_headers'], h) != normalize(hv, h) for p in interior)
        c['home_present_interior_absent'] += bool(hv) and any(not p[h + '_headers'] for p in interior)
        c['home_absent_interior_present'] += not hv and any(p[h + '_headers'] for p in interior)
    assert all(summary['headers'][h][k] == v for k, v in counts[h].items())
    assert counts[h]['presence_mismatch'] <= counts[h]['normalized_mismatch'] <= counts[h]['raw_mismatch']

fixed = {d for d, g in groups.items() if len(g) == 20}
assert len(fixed) == 181 and {r['domain'] for r in budget} == fixed
assert len(budget) == 181 * 6 * 2
assert len({(r['domain'], r['header'], r['page_budget']) for r in budget}) == len(budget)
budget_counts = Counter()
for r in budget:
    h, k = r['header'], r['page_budget']
    g = sorted(groups[r['domain']], key=lambda p: p['attempt'])
    assert g[0]['is_homepage']
    home = g[0][h + '_headers']
    expected = {
        'presence_difference_detected': any(bool(p[h + '_headers']) != bool(home) for p in g[:k]),
        'normalized_difference_detected': any(normalize(p[h + '_headers'], h) != normalize(home, h) for p in g[:k]),
    }
    for metric, value in expected.items():
        assert r[metric] == value
        budget_counts[h, k, metric] += value

selection = list(csv.DictReader((DATA / 'selection.csv').open()))
assert len(selection) == 1000
assert sum(r['included'] == 'True' for r in selection) == 200
assert sum('no_completed_record_after_user_stop' in r['exclusion_reasons'] for r in selection) == 145
assert sum('beyond_requested_site_cap' in r['exclusion_reasons'] for r in selection) == 47
coverage = Counter(len(g) for g in groups.values())

def pct(n, d):
    return f'{n:,}/{d:,} ({100*n/d:.1f}%)'

tables = []
def table(stem, title, fields, rows, caption):
    with (OUT / 'tables' / f'{stem}.csv').open('w', newline='') as f:
        w = csv.writer(f)
        w.writerow(fields)
        w.writerows(rows)
    tables.append((stem, title, fields, rows, caption))

table('t1_cohort', 'Table 1. Cohort construction', ['Stage', 'Domains'], [
    ['Planned sample', 1000], ['Completed domain records at stop', 855],
    ['No completed record at stop', 145], ['Completed but failed inclusion criteria', 608],
    ['Eligible homepage and at least 12 eligible pages', 247],
    ['Qualifying sites omitted by the seeded cap', 47], ['Final analysis cohort', 200]],
    'Selection of the final cohort from the frozen Tranco Y82ZG sample. The 855 completed records divide into 608 nonqualifying and 247 qualifying domains; the 247 divide into 200 selected and 47 omitted domains. The 145 without a completed record are not classified as crawl failures. Rows are stages and branches, not additive categories.')
table('t2_delivery', 'Table 2. Observed header delivery', ['Header', 'Homepages', 'Eligible pages'], [
    [label, pct(counts[h]['homepages_present'], 200), pct(counts[h]['pages_present'], 3943)] for h, label in headers.items()],
    'Header-field presence among 200 homepages and 3,943 eligible HTML pages. The page denominator includes homepages and weights sites by their observed page counts. Presence does not establish policy validity or effectiveness; report-only CSP is separate from enforced CSP.')
table('t3_differences', 'Table 3. Within-site differences', ['Header', 'Presence', 'Raw', 'Normalized'], [
    [label] + [pct(counts[h][metric], 200) for metric in ('presence_mismatch', 'raw_mismatch', 'normalized_mismatch')]
    for h, label in headers.items()],
    'Sites with at least one eligible interior page differing from the homepage, out of 200 sites. Presence differences concern whether a field is delivered. Raw differences compare ordered field-value lists. Normalized differences apply conservative text transformations. These metrics overlap and must not be added; normalized difference does not establish a security weakness.')
table('t4_direction', 'Table 4. Direction of presence differences', ['Header', 'Home present; interior absent', 'Home absent; interior present'], [
    [label, pct(counts[h]['home_present_interior_absent'], counts[h]['homepages_present']),
     pct(counts[h]['home_absent_interior_present'], 200-counts[h]['homepages_present'])]
    for h, label in headers.items()],
    'Each numerator counts sites with at least one interior response in the stated direction. Denominators are conditional: home-present sites in the second column and home-absent sites in the third. Missing HSTS on a response does not establish absence of cached browser protection.')
table('t5_page_budget', 'Table 5. Differences detected at each page budget', ['Pages/site', 'CSP presence', 'CSP normalized', 'HSTS presence', 'HSTS normalized'], [
    [k] + [pct(budget_counts[h, k, metric + '_difference_detected'], 181) for h in ('csp', 'hsts') for metric in ('presence', 'normalized')]
    for k in (1, 5, 6, 10, 12, 20)],
    'All budgets use the same 181 sites with 20 eligible pages. Each budget is a prefix of eligible collection order and includes the homepage. Counts indicate sites with any homepage-relative difference in that prefix. Twenty pages provide an observed comparison endpoint, not complete-site ground truth. One page yields zero differences by definition.')
table('t6_rank', 'Table 6. Rank allocation and retained coverage', ['Tranco rank band', 'Planned domains', 'Retained domains', 'Eligible pages'], [
    [display, planned, summary['strata'][key]['sampled'], summary['strata'][key]['eligible_pages']]
    for display, key, planned in [('1–100', '1-100', 100), ('101–1,000', '101-1000', 450), ('1,001–10,000', '1001-10000', 450)]],
    'Planned and retained rank strata. See the machine-readable band labels in stats.json. Unequal allocation and post-collection inclusion mean that the final cohort is not a uniform random sample of the web.')
table('t7_coverage', 'Table 7. Eligible pages per retained site', ['Eligible pages', 'Sites'], [[n, coverage[n]] for n in range(12, 21)],
      'Eligible page counts for the final 200 sites, including one homepage per site. There are 3,943 pages in total, with mean 19.715 and median 20. A distinct final URL defines a page; distinct content is not guaranteed.')

# Published counts transcribed from Calzavara et al., NDSS 2021, Tables III–V,
# printed pages 7–8: https://www.dais.unive.it/~calzavara/papers/ndss21.pdf
# These are literature results, not observations or aligned metrics from our crawl.
table('t8_prior_work', 'Table 8. Prior findings and this study: different metrics',
      ['Topic', 'Calzavara et al. [R1]', 'This study', 'Comparison limit'], [
    ['CSP', pct(200, 433) + ' origins with at least one safe CSP have inconsistent safe-CSP use (Table III)',
     pct(counts['csp']['presence_mismatch'], 200) + ' sites: presence mismatch; ' + pct(counts['csp']['normalized_mismatch'], 200) + ' sites: normalized mismatch',
     'We do not classify safe CSP; our denominator includes sites without CSP.'],
    ['HSTS within an origin', pct(2323, 14112) + ' HSTS-activating origins have inconsistent activation (Table IV; positive max-age versus otherwise)',
     pct(counts['hsts']['presence_mismatch'], 200) + ' sites: presence mismatch; ' + pct(counts['hsts']['normalized_mismatch'], 200) + ' sites: normalized mismatch',
     'We compare delivery and text across all retained sites, not activation states among adopters.'],
    ['HSTS across a site', pct(4351, 5352) + ' HSTS-using sites are site-inconsistent (Table V; root/subdomain policy)',
     'Not measured', 'One canonical origin per sampled domain; no cross-subdomain or preload evaluation.']],
    'Contextual comparison with Calzavara et al. (NDSS 2021), Tables III–V [R1], and our final 200-site dataset [D1]. Percentages are calculated from the displayed counts and rounded to one decimal. Definitions and denominators differ: columns are not an improvement/degradation comparison. Our mismatch means at least one eligible interior page differs from the homepage. See PRIOR_WORK_COMPARISON.md for methods, source links, and interpretation.')

md = ['# Tables for the report', '', 'Recommended main-paper tables: 2, 3, and 4. Use Figure 1 for selection and Figure 3 for page-budget results. Table 8 supports the promised prior-work comparison; read [the comparison guide](PRIOR_WORK_COMPARISON.md) before using it. Tables 1, 5, 6, and 7 provide optional alternatives or supporting detail. Renumber whichever items you choose.', '']
html_parts = ['<!doctype html><html><head><meta charset="utf-8"><title>Report tables</title><style>body{font:16px Georgia;max-width:1050px;margin:35px auto;color:#172b3a}table{border-collapse:collapse;width:100%;margin:18px 0}th,td{padding:9px 12px;text-align:right;border-bottom:1px solid #d5dce2}th:first-child,td:first-child{text-align:left}th{background:#edf2f5}p{line-height:1.45}section{margin-bottom:40px}</style></head><body><h1>Report tables</h1>']
def tex(s):
    return str(s).replace('&', r'\&').replace('%', r'\%').replace('_', r'\_').replace('–', '--')
for stem, title, fields, rows, caption in tables:
    wide = stem == 't8_prior_work'
    alignment = ['---'] * len(fields) if wide else ['---'] + ['---:']*(len(fields)-1)
    md += [f'## {title}', '', '| ' + ' | '.join(fields) + ' |', '| ' + ' | '.join(alignment) + ' |']
    md += ['| ' + ' | '.join(map(str, r)) + ' |' for r in rows]
    md += ['', '**Caption:** ' + caption, '', f'[CSV](tables/{stem}.csv) · [LaTeX](tables/{stem}.tex)', '']
    environment = 'table*' if wide else 'table'
    columns = r'p{.12\textwidth}p{.25\textwidth}p{.25\textwidth}p{.25\textwidth}' if wide else 'l' + 'r'*(len(fields)-1)
    latex = ['% Requires \\usepackage{booktabs}; use table* for wide tables in two-column formats.', '\\begin{' + environment + '}[t]', '\\centering', '\\small', '\\caption{' + tex(caption) + '}', '\\label{tab:' + stem + '}', '\\begin{tabular}{' + columns + '}', '\\toprule', ' & '.join(map(tex, fields)) + r' \\', '\\midrule']
    latex += [' & '.join(map(tex, row)) + r' \\' for row in rows]
    latex += ['\\bottomrule', '\\end{tabular}', '\\end{' + environment + '}', '']
    (OUT / 'tables' / f'{stem}.tex').write_text('\n'.join(latex))
    cell_style = ' style="text-align:left;vertical-align:top"' if wide else ''
    html_parts += ['<section><h2>' + title + '</h2><table><tr>' + ''.join('<th'+cell_style+'>'+html.escape(f)+'</th>' for f in fields) + '</tr>']
    html_parts += ['<tr>' + ''.join('<td'+cell_style+'>'+html.escape(str(v))+'</td>' for v in row) + '</tr>' for row in rows]
    html_parts += ['</table><p><b>Caption:</b> ' + html.escape(caption) + '</p></section>']
(OUT / 'TABLES.md').write_text('\n'.join(md))
(OUT / 'tables.html').write_text('\n'.join(html_parts) + '</body></html>')

# Plain spreadsheet-style plots, rendered directly from the verified counts.
# Fixed SVG IDs and no export date make the vector output easier to reproduce.
plt.rcParams.update({'font.family': ['Arial', 'DejaVu Sans'], 'font.size': 10,
    'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#777777',
    'axes.linewidth': .7, 'axes.labelcolor': '#333333', 'text.color': '#333333',
    'xtick.color': '#555555', 'ytick.color': '#555555', 'svg.fonttype': 'none',
    'svg.hashsalt': 'netsec-200-site-study', 'savefig.facecolor': 'white'})
BLUE, RED, YELLOW = '#4285F4', '#DB4437', '#F4B400'
plot_data = OUT / 'figures/data'
plot_data.mkdir(exist_ok=True)
def plot_csv(name, fields, rows):
    with (plot_data / name).open('w', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(fields)
        writer.writerows(rows)
plot_csv('cohort_flow.csv', ['stage', 'domains'], tables[0][3])
plot_csv('header_differences.csv', ['header', 'presence', 'normalized', 'raw', 'site_denominator'],
         [[label, counts[h]['presence_mismatch'], counts[h]['normalized_mismatch'], counts[h]['raw_mismatch'], 200]
          for h, label in headers.items()])
plot_csv('page_budget.csv', ['pages_per_site', 'csp_presence', 'csp_normalized', 'hsts_presence', 'hsts_normalized', 'site_denominator'],
         [[k] + [budget_counts[h, k, m + '_difference_detected'] for h in ('csp', 'hsts') for m in ('presence', 'normalized')] + [181]
          for k in (1, 5, 6, 10, 12, 20)])
plot_csv('page_coverage.csv', ['eligible_pages_per_site', 'sites', 'site_denominator'],
         [[k, coverage[k], 200] for k in range(12, 21)])
def save(fig, stem):
    fig.savefig(OUT / 'figures' / f'{stem}.png', dpi=350, bbox_inches='tight',
                metadata={'Software': 'Python / Matplotlib; paper/build_assets.py'})
    fig.savefig(OUT / 'figures' / f'{stem}.svg', bbox_inches='tight',
                metadata={'Creator': 'Python / Matplotlib; paper/build_assets.py', 'Date': None})
    plt.close(fig)

fig, ax = plt.subplots(figsize=(8.4, 4.1))
ax.set(xlim=(0, 10), ylim=(0, 6)); ax.axis('off')
def box(x, y, text, width=4, fill='white'):
    ax.add_patch(FancyBboxPatch((x, y), width, .8, boxstyle='square,pad=0.06', linewidth=.8, edgecolor='#777777', facecolor=fill))
    ax.text(x+width/2, y+.4, text, ha='center', va='center', fontsize=10)
def arrow(x1, y1, x2, y2):
    ax.annotate('', (x2,y2), (x1,y1), arrowprops={'arrowstyle':'->','color':'#666666','lw':1})
box(.3, 5, '1,000 domains in frozen sample')
box(.3, 3.45, '855 completed domain records')
box(.3, 1.9, '247 qualify: ≥12 eligible pages\nincluding an eligible homepage')
box(.3, .35, '200 selected sites\n3,943 pages; 12–20 per site', fill='#F2F2F2')
box(5.6, 4.2, '145 without a completed record')
box(5.6, 2.65, '608 completed, do not qualify')
box(5.6, 1.1, '47 qualifying sites omitted by cap')
for y in (5,3.45,1.9): arrow(2.3,y,2.3,y-.75)
for y in (5,3.45,1.9): arrow(4.3,y+.15,5.5,y-.4)
ax.text(5.6,.25,'Cap: seeded sample of qualifying domains\nCollection ended before all domains completed',fontsize=9,va='center',color='#555555')
save(fig,'f1_cohort_flow')

fig, ax = plt.subplots(figsize=(7.3,3.8))
x = list(range(3))
for offset, key, label, color in [(-.23,'presence_mismatch','Presence',BLUE),(0,'normalized_mismatch','Normalized',RED),(.23,'raw_mismatch','Raw',YELLOW)]:
    values = [counts[h][key] for h in headers]
    bars = ax.bar([i+offset for i in x], values, width=.21, label=label, color=color)
    ax.bar_label(bars, padding=3, fontsize=9)
ax.set_xticks(x, headers.values())
ax.set_ylim(0,55); ax.set_ylabel('Sites with a difference (N = 200)')
ax.set_yticks(range(0,51,10)); ax.grid(axis='y', color='#EEEEEE', linewidth=.7); ax.set_axisbelow(True)
ax.legend(ncols=3,loc='lower center',bbox_to_anchor=(.5,1),frameon=False)
fig.tight_layout(); save(fig,'f2_header_differences')

fig, axes = plt.subplots(1,2,figsize=(8.4,3.7),sharey=True)
ks = [1,5,6,10,12,20]
for ax, h, title in zip(axes, ['csp','hsts'], ['Enforced CSP','HSTS']):
    for metric, label, color, style, marker in [('normalized','Normalized',RED,'-','o'),('presence','Presence',BLUE,'--','s')]:
        values = [budget_counts[h,k,metric+'_difference_detected'] for k in ks]
        ax.plot(ks,values,label=label,color=color,linestyle=style,marker=marker,lw=1.8,ms=4)
        for k,v in zip(ks,values):
            if k in (6,12,20):
                ax.annotate(str(v),(k,v),xytext=(0,7 if metric=='normalized' else -13),textcoords='offset points',ha='center',fontsize=9,color=color)
    ax.set_title(title, fontsize=11, fontweight='normal'); ax.set_xlim(.5,21); ax.set_ylim(0,50)
    ax.set_xticks([1,6,12,20]); ax.set_xlabel('Eligible pages per site (includes home)')
    ax.grid(axis='y',color='#EEEEEE',linewidth=.7); ax.set_axisbelow(True)
axes[0].set_ylabel('Sites with a difference (fixed N = 181)')
axes[1].legend(loc='upper left',frameon=False)
fig.tight_layout(); save(fig,'f3_page_budget')

fig, ax = plt.subplots(figsize=(6.5,3.3))
bars = ax.bar(range(12,21),[coverage[k] for k in range(12,21)],color=BLUE,width=.7)
ax.bar_label(bars,padding=3)
ax.set(xticks=list(range(12,21)),ylim=(0,205),xlabel='Eligible pages per site (includes home)',ylabel='Sites (N = 200)')
ax.grid(axis='y',color='#EEEEEE',linewidth=.7); ax.set_axisbelow(True)
fig.tight_layout(); save(fig,'f4_page_coverage')

stats = {'cohort_sites':len(sites),'eligible_pages':len(pages),'mean_pages':statistics.mean(map(len,groups.values())),
         'median_pages':statistics.median(map(len,groups.values())),'coverage':dict(sorted(coverage.items())),
         'header_counts':counts,'budget_cohort_sites':len(fixed),'rank_strata':summary['strata'],
         'budget_counts':[{'header':h,'pages':k,'metric':m,'sites':v,'denominator':181} for (h,k,m),v in sorted(budget_counts.items())]}
(OUT/'stats.json').write_text(json.dumps(stats,indent=2)+'\n')
inputs = [EXPORTS/n for n in ['pages.json','sites.json','summary.json','page_budget.json','difference_examples.json']]
inputs += [DATA/'selection.csv',DATA/'sample.csv',DATA/'sample.provenance.json',DATA/'raw/metadata.json']
(OUT/'input_hashes.json').write_text(json.dumps({str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs},indent=2)+'\n')
(OUT/'validation.json').write_text(json.dumps({'status':'passed','sites':200,'pages':3943,'fixed_budget_sites':181,
    'checks':['Cohort counts and unique final URLs','Eligible homepage per site','All headline header metrics independently recomputed from page headers',
              'Every page-budget flag recomputed in attempt order','Summary reconciliation','Selection audit counts'],
    'python':__import__('sys').version.split()[0],'matplotlib':matplotlib.__version__},indent=2)+'\n')

# A review sheet keeps all four renders visible without replacing the full-size PNGs.
canvas = Image.new('RGB',(1600,1000),'white')
for i,path in enumerate(sorted((OUT/'figures').glob('f*.png'))):
    im = Image.open(path).convert('RGB'); im.thumbnail((780,460))
    x,y = 10+(i%2)*800,30+(i//2)*500
    canvas.paste(im,(x,y)); ImageDraw.Draw(canvas).text((x,y-20),path.stem,fill='black')
canvas.save(OUT/'figures/contact_sheet.png')
print(json.dumps({'status':'passed','sites':200,'pages':3943,'budget_sites':181,'tables':len(tables),'figures':4}))
