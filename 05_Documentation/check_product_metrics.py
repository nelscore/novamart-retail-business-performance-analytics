"""Run with Python 3 to reconcile the published product figures to order lines."""
import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def rows(path):
    with (ROOT / path).open(encoding="utf-8-sig", newline="") as source:
        yield from csv.DictReader(source)


def product(row):
    return row["Product ID"], row["Product Name"]


def main():
    profit = defaultdict(Decimal)
    sales = defaultdict(Decimal)
    orders = set()
    customers = set()
    lines = 0
    for row in rows("02_Data/Cleaned/02_cleaned_dataset.csv"):
        key = product(row)
        profit[key] += Decimal(row["Profit"])
        sales[key] += Decimal(row["Sales"])
        orders.add(row["Order ID"])
        customers.add(row["Customer ID"])
        lines += 1
    revenue = sum(sales.values())
    loss_count = sum(amount < 0 for amount in profit.values())
    top_share = sum(sorted(sales.values(), reverse=True)[:20]) / revenue
    assert (lines, len(orders), len(customers)) == (9994, 5009, 793)
    assert (len({key[0] for key in profit}), len(profit), loss_count) == (1862, 1894, 304)
    assert revenue == Decimal("2297200.8603") and sum(profit.values()) == Decimal("286397.0217")
    assert round(top_share * 100, 1) == Decimal("16.9")
    for path in ("08_product_analysis.csv", "14_product_pareto.csv"):
        records = list(rows("03_Analysis/" + path))
        assert len(records) == len(profit) and {product(row) for row in records} == set(profit)
        for row in records:
            key = product(row)
            assert Decimal(row["Profit"]) == profit[key], key
            assert abs(Decimal(row["Revenue"]) - sales[key]) < Decimal("0.000001"), key
    print(f"{loss_count} loss-making ID/name pairs out of {len(profit)}. Top 20 revenue share: {top_share:.1%}.")


if __name__ == "__main__":
    main()
