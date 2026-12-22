import unittest
from replay import decide, policy, replay


class ReplayTests(unittest.TestCase):
    rules = policy("current.json")
    row = dict(id="x", score=680, income=5000, debt=2000)

    def test_inclusive_limits(self):
        self.assertEqual(decide(self.row, self.rules), "pass")

    def test_both_reasons(self):
        self.assertEqual(decide(dict(self.row, score=679, debt=2001), self.rules), "score+debt")

    def test_bad_income(self):
        with self.assertRaises(ValueError):
            decide(dict(self.row, income=0), self.rules)

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            list(replay([self.row] * 2, self.rules, self.rules))
