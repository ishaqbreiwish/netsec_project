"""Export only sites with an eligible homepage and a minimum eligible-page count."""
import argparse
import csv
import hashlib
import json
import random
from collections import Counter
from pathlib import Path

from .analyze import describe, summarize, write_csv


def select_cohort(tables, min_pages=8, max_sites=None, selection_seed=20261205):
    if min_pages < 2:
        raise ValueError('min_pages must be at least 2, including the homepage')
    pages, sites, visits, examples, curves = tables
    decisions = []
    for site in sites:
        reasons = []
        if not site['homepage_eligible']:
            reasons.append('no_eligible_homepage')
        if site['eligible_pages'] < min_pages:
            reasons.append('fewer_than_minimum_eligible_pages')
        decisions.append({k: site[k] for k in ('domain', 'rank', 'stratum', 'attempted_pages', 'eligible_pages', 'homepage_eligible', 'stop_reason')})
        decisions[-1].update(included=not reasons, exclusion_reasons=reasons)
    retained = {d['domain'] for d in decisions if d['included']}
    qualifying_count = len(retained)
    if max_sites is not None:
        if max_sites < 1:
            raise ValueError('max_sites must be positive')
        if len(retained) > max_sites:
            retained = set(random.Random(selection_seed).sample(sorted(retained), max_sites))
            for decision in decisions:
                if decision['included'] and decision['domain'] not in retained:
                    decision.update(included=False, exclusion_reasons=['beyond_requested_site_cap'])
    attempts = [r for r in pages if r['domain'] in retained]
    clean_pages = [r for r in attempts if r['eligible']]
    clean_sites = [s for s in sites if s['domain'] in retained]
    summary = summarize(attempts, clean_sites)
    summary.update(original_sampled_domains=len(sites), retained_domains=len(retained),
                   qualifying_domains_before_site_cap=qualifying_count,
                   qualifying_domains_excluded_by_cap=qualifying_count-len(retained),
                   maximum_sites_requested=max_sites, site_selection_seed=selection_seed,
                   excluded_domains=len(sites) - len(retained), minimum_eligible_pages=min_pages,
                   homepage_required=True, minimum_includes_homepage=True,
                   exported_page_rows=len(clean_pages),
                   minimum_observed_pages=min((s['eligible_pages'] for s in clean_sites), default=None),
                   maximum_observed_pages=max((s['eligible_pages'] for s in clean_sites), default=None),
                   mean_eligible_pages_per_retained_site=len(clean_pages)/len(retained) if retained else None,
                   selection_strata={stratum: {'sampled': sum(s['stratum'] == stratum for s in sites),
                       'retained': sum(s['stratum'] == stratum for s in clean_sites)}
                       for stratum in sorted({s['stratum'] for s in sites})})
    # Make the guarantee executable: no attempt/error row can count toward the minimum.
    counts = Counter(r['domain'] for r in clean_pages)
    for site in clean_sites:
        assert counts[site['domain']] == site['eligible_pages'] >= min_pages
        assert sum(r['is_homepage'] for r in clean_pages if r['domain'] == site['domain']) == 1
        assert len({r['final_url'] for r in clean_pages if r['domain'] == site['domain']}) == counts[site['domain']]
    return {'pages': clean_pages, 'sites': clean_sites,
            'difference_examples': [r for r in examples if r['domain'] in retained],
            'page_budget': [r for r in curves if r['domain'] in retained]}, decisions, summary


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--run', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    p.add_argument('--min-pages', type=int, default=8)
    p.add_argument('--min-sites', type=int, default=1,
                   help='Refuse to publish a cohort smaller than this target')
    p.add_argument('--max-sites', type=int)
    p.add_argument('--selection-seed', type=int, default=20261205)
    p.add_argument('--allow-partial', action='store_true',
                   help='Allow an explicitly user-stopped run; audit missing domain records')
    p.add_argument('--selection-output', type=Path, required=True,
                   help='All-site inclusion audit, stored outside the filtered data directory')
    a = p.parse_args()
    if a.min_pages < 2 or a.min_sites < 1:
        p.error('min-pages must be at least 2 and min-sites at least 1')
    if a.max_sites is not None and a.max_sites < a.min_sites:
        p.error('max-sites must be at least min-sites')
    meta = json.loads((a.run / 'metadata.json').read_text())
    partial = bool(a.allow_partial and meta.get('status') == 'stopped_by_user' and meta.get('stopped_at'))
    if not meta.get('last_completed_at') and not partial:
        p.error('collection has not completed')
    a.output.mkdir(parents=True, exist_ok=True)
    tables, decisions, summary = select_cohort(describe(a.run, meta['config']['pages']), a.min_pages,
                                               a.max_sites, a.selection_seed)
    if summary['retained_domains'] < a.min_sites:
        p.error(f"only {summary['retained_domains']} qualifying domains; target is {a.min_sites}")
    summary.update(minimum_sites_requested=a.min_sites, site_target_met=True,
                   page_budget_comparison_cohort_pages=meta['config']['pages'])
    sample = list(csv.DictReader(Path(meta['config']['sample']).open(newline='')))
    observed = {d['domain'] for d in decisions}
    if observed - {s['domain'] for s in sample}:
        p.error('result includes a domain outside the sample')
    missing = [s for s in sample if s['domain'] not in observed]
    if missing and not partial:
        p.error('run is missing sampled domain results')
    for site in missing:
        decisions.append(dict(site, attempted_pages=None, eligible_pages=None, homepage_eligible=None,
                              stop_reason='no_completed_record_after_user_stop', included=False,
                              exclusion_reasons=['no_completed_record_after_user_stop']))
    for stratum in {s['stratum'] for s in sample}:
        counts = summary['selection_strata'].setdefault(stratum, {'retained': 0})
        counts['sampled'] = sum(s['stratum'] == stratum for s in sample)
    summary.update(original_sampled_domains=len(sample), completed_domain_records=len(observed),
                   domains_without_completed_record=len(missing),
                   excluded_domains=len(sample)-summary['retained_domains'],
                   run_status=meta.get('status', 'complete'), partial_collection=partial)
    for name, rows in tables.items():
        write_csv(a.output / (name + '.csv'), rows, None if rows else ['domain'])
        (a.output / (name + '.json')).write_text(json.dumps(rows, indent=2) + '\n')
    a.selection_output.parent.mkdir(parents=True, exist_ok=True)
    write_csv(a.selection_output, decisions)
    summary.update(run_directory=str(a.run), collected_from=meta['started_at'],
                   collected_to=meta.get('last_completed_at') or meta['stopped_at'], selection_audit=str(a.selection_output))
    (a.output / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n')
    manifest = {str(path): hashlib.sha256(path.read_bytes()).hexdigest() for path in sorted(a.run.glob('*.json'))}
    (a.output / 'input_manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
    print(json.dumps({k: summary[k] for k in ('original_sampled_domains', 'retained_domains', 'excluded_domains', 'eligible_pages', 'minimum_observed_pages', 'maximum_observed_pages', 'mean_eligible_pages_per_retained_site')}, indent=2))


if __name__ == '__main__':
    main()
