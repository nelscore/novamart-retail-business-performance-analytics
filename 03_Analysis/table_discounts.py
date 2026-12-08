"""Rebuild the Tables discount review from published line-item data."""
import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

root = Path(__file__).resolve().parents[1]
bands = defaultdict(list)
with (root / "02_Data/Cleaned/02_cleaned_dataset.csv").open(encoding="utf-8-sig") as source:
    for row in csv.DictReader(source):
        if row["Sub-Category"] == "Tables":
            bands[row["Discount Band"]].append(row)
with (root / "03_Analysis/tables_by_discount.csv").open("w", encoding="utf-8", newline="") as output:
    writer = csv.writer(output)
    writer.writerow(["discount_band","order_lines","distinct_orders","sales","profit","profit_margin"])
    total_profit = Decimal(0)
    for band, rows in sorted(bands.items(), key=lambda pair: min(Decimal(r["Discount"]) for r in pair[1])):
        sales = sum(Decimal(r["Sales"]) for r in rows)
        profit = sum(Decimal(r["Profit"]) for r in rows)
        total_profit += profit
        writer.writerow([band,len(rows),len({r["Order ID"] for r in rows}),sales,profit,round(profit/sales,6)])
    assert total_profit == Decimal("-17725.4811")
