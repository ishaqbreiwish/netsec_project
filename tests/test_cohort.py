import json
import tempfile
import unittest
from argparse import Namespace
from collections import Counter
from pathlib import Path
from unittest.mock import patch

from netsec.analyze import describe
from netsec.cohort import select_cohort
from netsec.collect import Client, HEADERS, SiteBudgetExceeded


class CohortTests(unittest.TestCase):
    def fixture(self, path, domain, count, home=True, review_last=False, failures=0):
        identity = {'domain': domain, 'rank': '1', 'stratum': '1-100'}
        rows = []
        for i in range(count + failures):
            url = f'https://{domain}/' + (f'p{i}' if i else '')
            rows.append(dict(identity, requested_url=url, final_url=url, attempt=i+1,
                             is_homepage=i == 0, eligible=i < count and (home or i > 0),
                             headers={h: [] for h in HEADERS}, depth=int(i > 0),
                             timestamp='2026-12-05T00:00:00+00:00', status=200 if i < count else 503))
        robots = [{'url': f'https://{domain}/robots.txt', 'timestamp': '2026-12-05T00:00:00+00:00',
                   'decision': 'parsed', 'status': 200,
                   'body': 'User-agent: *\nDisallow: /p7$' if review_last else 'User-agent: *\nDisallow:'}]
        data = dict(site=identity, rows=rows, robots=robots, eligible_pages=sum(r['eligible'] for r in rows),
                    canonical_origin=['https', domain, 443], stop_reason='frontier_exhausted', elapsed_seconds=1)
        (path / (domain + '.json')).write_text(json.dumps(data))

    def test_eight_page_boundary_review_and_homepage_requirement(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)
            self.fixture(path, 'seven.example', 7, failures=5)
            self.fixture(path, 'eight.example', 8, failures=3)
            self.fixture(path, 'nine.example', 9)
            self.fixture(path, 'nohome.example', 9, home=False)
            self.fixture(path, 'review.example', 8, review_last=True)
            before = {p.name: p.read_bytes() for p in path.glob('*.json')}
            tables, decisions, summary = select_cohort(describe(path), 8)
            self.assertEqual({s['domain'] for s in tables['sites']}, {'eight.example', 'nine.example'})
            self.assertEqual(Counter(p['domain'] for p in tables['pages']), {'eight.example': 8, 'nine.example': 9})
            self.assertEqual(summary['eligible_pages'], 17)
            self.assertEqual(summary['attempted_pages'], 20)
            self.assertEqual(summary['headers']['csp']['eligible_page_denominator'], 17)
            self.assertEqual(summary['headers']['csp']['comparable_domain_denominator'], 2)
            self.assertEqual(summary['excluded_domains'], 3)
            self.assertEqual(next(d for d in decisions if d['domain'] == 'review.example')['eligible_pages'], 7)
            self.assertTrue(all(p['eligible'] for p in tables['pages']))
            self.assertEqual(before, {p.name: p.read_bytes() for p in path.glob('*.json')})

    def test_thirty_page_cutoff_and_sixty_page_comparison_cohort(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)
            for count in (29, 30, 59, 60):
                self.fixture(path, f'count{count}.example', count)
            tables, decisions, summary = select_cohort(describe(path, page_budget_cap=60), 30)
            self.assertEqual({s['domain'] for s in tables['sites']}, {'count30.example', 'count59.example', 'count60.example'})
            self.assertEqual(summary['eligible_pages'], 149)
            self.assertEqual({r['domain'] for r in tables['page_budget']}, {'count60.example'})
            self.assertEqual({r['page_budget'] for r in tables['page_budget']}, {1, 5, 10, 20, 30, 40, 60})
            self.assertEqual(len(tables['page_budget']), 14)

    def test_twelve_page_cutoff_and_twenty_page_comparison_cohort(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)
            for count in (11, 12, 19, 20):
                self.fixture(path, f'count{count}.example', count)
            tables, decisions, summary = select_cohort(describe(path, page_budget_cap=20), 12)
            self.assertEqual({s['domain'] for s in tables['sites']}, {'count12.example', 'count19.example', 'count20.example'})
            self.assertEqual(summary['eligible_pages'], 51)
            self.assertEqual({r['domain'] for r in tables['page_budget']}, {'count20.example'})
            self.assertEqual({r['page_budget'] for r in tables['page_budget']}, {1, 5, 6, 10, 12, 20})
            self.assertEqual(len(tables['page_budget']), 12)

    def test_empty_cohort_and_invalid_minimum(self):
        tables, decisions, summary = select_cohort(([], [], [], [], []), 8)
        self.assertEqual(tables['pages'], [])
        self.assertIsNone(summary['mean_eligible_pages_per_retained_site'])
        self.assertEqual(summary['retained_domains'], 0)
        with self.assertRaises(ValueError):
            select_cohort(([], [], [], [], []), 1)

    def test_fixed_seed_site_cap_preserves_minimum_and_audits_extra_sites(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)
            for i in range(5):
                self.fixture(path, f'site{i}.example', 12)
            original = describe(path, page_budget_cap=20)
            tables, decisions, summary = select_cohort(original, 12, max_sites=3, selection_seed=17)
            repeated = select_cohort(original, 12, max_sites=3, selection_seed=17)
            self.assertEqual(tables, repeated[0])
            self.assertEqual(len(tables['sites']), 3)
            self.assertEqual(len(tables['pages']), 36)
            self.assertEqual(summary['qualifying_domains_before_site_cap'], 5)
            self.assertEqual(summary['qualifying_domains_excluded_by_cap'], 2)
            self.assertEqual(sum(d['exclusion_reasons'] == ['beyond_requested_site_cap'] for d in decisions), 2)

    def test_long_robots_delay_stops_without_shortening_it(self):
        client = Client(Namespace(delay=0.5, timeout=10, max_bytes=1000))
        client.deadline = 105
        client.last['example.com'] = 100
        with patch('netsec.collect.public_host'), patch('netsec.collect.time.monotonic', return_value=100), patch('netsec.collect.time.sleep') as sleep:
            with self.assertRaises(SiteBudgetExceeded):
                client.request('https://example.com/', delay=30)
            sleep.assert_not_called()


if __name__ == '__main__':
    unittest.main()
