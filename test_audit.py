import csv
import unittest
from decimal import Decimal
from io import StringIO
from pathlib import Path

from audit import payoff, report


HERE = Path(__file__).parent
TEMPLATE = (HERE / "journal.csv").read_text(encoding="utf-8")
ROW = "A1,A,FILLED,50,47,0.90,0.45,48.50,2"


def run_rows(*rows, extra="0"):
    return report(StringIO(TEMPLATE + "\n".join(rows)), extra)


class JournalTests(unittest.TestCase):
    def test_synthetic_example(self):
        with (HERE / "example.csv").open(encoding="utf-8", newline="") as stream:
            output = report(stream, "3")
        for expected in (
            "8 decisions", "FILLED 5  PASS 1  INSUFFICIENT_DATA 1  UNFILLED 1",
            "Complete pairs 4/5", "D1 missing close_debit",
            "A1  A  +43.00  -62.00  +105.00", "Groups 3", "early 3/4  hold 2/4",
            "Early +7.00  |  Hold -175.00  |  Difference +182.00",
            "excluding best group (A) -54.00", "3.00 extra USD per round trip -5.00",
        ):
            self.assertIn(expected, output)

    def test_payoff_boundaries(self):
        for spot, hold in [("0", -212), ("47", -212), ("49.12", 0), ("50", 88), ("55", 88)]:
            with self.subTest(spot=spot):
                self.assertEqual(payoff(["50", "47", ".90", "3", spot, "2"]), (-212, hold))
        penny = payoff(["50", "47", ".0001", "0", "50", "0"])
        self.assertEqual(penny, (Decimal("0.01"), Decimal("0.01")))

    def test_no_imputed_prices(self):
        self.assertIn("No complete pairs", run_rows())
        result = run_rows("P1,G,FILLED,50,47,.9,.1,,2", "P2,G,FILLED,50,47,.9,,,2")
        self.assertIn("Complete pairs 0/2", result)
        self.assertIn("P1 missing expiry_spot", result)
        self.assertIn("P2 missing close_debit, expiry_spot", result)

    def test_zero_payoff_is_not_a_win(self):
        result = run_rows("A1,A,FILLED,50,47,.90,.88,49.12,2")
        self.assertIn("early 0/1  hold 0/1", result)
        self.assertIn("unavailable with one group", result)

    def test_bad_structure(self):
        with self.assertRaises(ValueError):
            report(StringIO("wrong,header\n"))
        with self.assertRaisesRegex(ValueError, "duplicate"):
            run_rows(ROW, ROW)
        for row in (ROW + ",", ROW[:-2], "A1,A,OTHER,,,,,,", "A1,A,PASS,,,,,,2", '"open'):
            with self.subTest(row=row), self.assertRaises((ValueError, csv.Error)):
                run_rows(row)

    def test_bad_inputs(self):
        for index, bad in (
            (0, "=A1"), (1, "@evil"), (3, "46"), (4, "0"), (5, "3"), (5, "0"),
            (5, "1e2"), (5, "NaN"), (6, "-1"), (6, "3.01"), (7, "Infinity"),
            (7, "-1"), (7, "1.00001"), (8, ""), (8, ".001"), (8, "-1"),
        ):
            row = ROW.split(",")
            row[index] = bad
            with self.subTest(index=index, bad=bad), self.assertRaises(ValueError):
                run_rows(",".join(row))
        for bad in ("-1", "NaN", "1.0001"):
            with self.assertRaises(ValueError):
                run_rows(ROW, extra=bad)


if __name__ == "__main__":
    unittest.main()
