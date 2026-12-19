import unittest
from orbit import comparisons, supplier, brief

class TestOrbit(unittest.TestCase):
    def test_sequence(self):
        data = comparisons()
        self.assertEqual(len(data),24)
        for row in data:
            self.assertLess(row['guide_date'],row['date'])
            self.assertIsNone(row['consensus'])
            self.assertEqual(row['actual']-row['mid'],row['gap'])
        self.assertEqual(sum(bool(row['preliminary']) for row in data),1)

    def test_example(self):
        row = brief('FY2027 Q3','002837')
        self.assertEqual(row['issuer']['actual'],115844)
        self.assertEqual(row['issuer']['mid'],108000)
        self.assertEqual(row['issuer']['gap_pct'],7.263)
        self.assertEqual(row['company']['results']['parent_profit_yoy'],-7.62)
        self.assertEqual(row['company']['nvidia_order'],'unverified')

    def test_asof(self):
        self.assertIsNone(supplier('002028','2026-10-24')['results'])
        self.assertIsNone(brief('FY2024 Q1','002837')['company']['business'])
        with self.assertRaises(ValueError):
            supplier('unknown','2026-10-30')

if __name__=='__main__':
    unittest.main()

