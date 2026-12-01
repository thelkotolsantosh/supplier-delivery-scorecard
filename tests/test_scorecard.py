import unittest
from datetime import date
from io import StringIO
from scorecard import scorecard

HEADER = "line_id,supplier,promised,received\n"
CUTOFF = date(2026, 11, 30)


class ScorecardTests(unittest.TestCase):
    def test_example(self):
        with open("examples/lines.csv") as source:
            self.assertEqual(scorecard(source, CUTOFF), {"Atlas": dict(on_time=1,
                             late=1, open=1, due_lines=3, on_time_pct=33.33)})

    def test_missing_receipt(self):
        result = scorecard(StringIO(HEADER + "1,A,2026-11-30,\n"), CUTOFF)
        self.assertEqual(result["A"]["open"], 1)

    def test_duplicate(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            scorecard(StringIO(HEADER + "1,A,2026-11-29,\n" * 2), CUTOFF)

    def test_malformed(self):
        for row in ["1,A,invalid,", "1,A", "1,,2026-11-30,"]:
            with self.subTest(row=row), self.assertRaisesRegex(ValueError, "line 2"):
                scorecard(StringIO(HEADER + row), CUTOFF)
