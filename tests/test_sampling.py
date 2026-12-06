import unittest
from collections import Counter
from netsec.prepare import select_rows


class SamplingTests(unittest.TestCase):
    def setUp(self):
        self.rows = [[str(i), f'domain{i}.example'] for i in range(1, 10001)]

    def test_scaled_sample_unique_ranked_reproducible_and_allocated(self):
        rows = select_rows(self.rows, 1000, 20261205, [100, 450, 450])
        self.assertEqual(rows, select_rows(self.rows, 1000, 20261205, [100, 450, 450]))
        self.assertEqual(len({r[1] for r in rows}), 1000)
        self.assertEqual(Counter(r[2] for r in rows), {'1-100':100, '101-1000':450, '1001-10000':450})
        self.assertEqual([int(r[0]) for r in rows[:100]], list(range(1,101)))
        self.assertEqual(rows, sorted(rows,key=lambda r:int(r[0])))

    def test_rejects_overflow_and_inconsistent_counts(self):
        for sites, allocation in [(1000,None),(1000,[101,449,450]),(1000,[100,400,400]),(1000,[0,500,500])]:
            with self.assertRaises(ValueError):
                select_rows(self.rows,sites,1,allocation)
