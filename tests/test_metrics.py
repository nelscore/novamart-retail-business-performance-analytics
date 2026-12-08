import csv
import unittest
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    with (ROOT / path).open(encoding="utf-8-sig", newline="") as source:
        return list(csv.DictReader(source))


class DiscountBandTests(unittest.TestCase):
    def test_table_totals_reconcile(self):
        rows = read("03_Analysis/tables_by_discount.csv")
        self.assertEqual([row["discount_band"] for row in rows], ["0%", ">10-20%", ">20-40%", ">40%"])
        self.assertEqual(sum(int(row["order_lines"]) for row in rows), 319)
        self.assertEqual(sum(Decimal(row["sales"]) for row in rows), Decimal("206965.5320"))
        self.assertEqual(sum(Decimal(row["profit"]) for row in rows), Decimal("-17725.4811"))

    def test_labels_are_clean_utf8(self):
        rows = read("02_Data/Cleaned/02_cleaned_dataset.csv")
        self.assertEqual(len(rows), 9994)
        self.assertTrue(all("\ufffd" not in row["Discount Band"] for row in rows))
        self.assertEqual(
            {row["Discount Band"] for row in rows},
            {"0%", ">0-10%", ">10-20%", ">20-40%", ">40%"},
        )


class MatchedComparisonTests(unittest.TestCase):
    def test_matched_groups_and_coverage(self):
        rows = read("03_Analysis/matched_table_margins.csv")
        self.assertEqual(len(rows), 25)
        covered = sum(int(row["up_to_20_lines"]) + int(row["above_20_lines"]) for row in rows)
        self.assertEqual(covered, 72)
        self.assertTrue(all(Decimal(row["margin_change_pp"]) < 0 for row in rows))


class CategoryAndQaTests(unittest.TestCase):
    def test_category_totals_reconcile(self):
        rows = read("03_Analysis/09_category_analysis.csv")
        self.assertEqual(len(rows), 3)
        self.assertEqual(sum(Decimal(row["Revenue"]) for row in rows), Decimal("2297200.8603"))
        self.assertEqual(sum(Decimal(row["Profit"]) for row in rows), Decimal("286397.0217"))
        furniture = next(row for row in rows if row["Category"] == "Furniture")
        self.assertAlmostEqual(float(furniture["Margin %"]), 0.024866951334588865, places=9)

    def test_every_qa_check_passes(self):
        rows = read("05_Documentation/21_final_QA_validation.csv")
        self.assertEqual(len(rows), 14)
        self.assertTrue(all(row["Status"] == "PASS" for row in rows))

    def test_workbook_is_present(self):
        workbook = ROOT / "04_Excel_Dashboard" / "NovaMart_Retail_Analytics.xlsx"
        self.assertGreater(workbook.stat().st_size, 50_000)


if __name__ == "__main__":
    unittest.main()
