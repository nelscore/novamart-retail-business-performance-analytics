"""Compare Tables margins for the same product and region across discount bands."""
import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

root = Path(__file__).resolve().parents[1]
groups = defaultdict(lambda: defaultdict(list))
all_lines = 0
with (root / "02_Data/Cleaned/02_cleaned_dataset.csv").open(encoding="utf-8-sig") as source:
    for row in csv.DictReader(source):
        if row["Sub-Category"] != "Tables":
            continue
        all_lines += 1
        key = row["Product ID"], row["Product Name"], row["Region"]
        discount = Decimal(row["Discount"])
        band = "above_20" if discount > Decimal("0.20") else "up_to_20"
        groups[key][band].append((Decimal(row["Profit"]), Decimal(row["Sales"])))

results = []
for key, bands in sorted(groups.items()):
    if len(bands) != 2:
        continue
    record = dict(zip(("product_id", "product_name", "region"), key))
    margins = []
    for band in ("up_to_20", "above_20"):
        lines = bands[band]
        profit = sum(item[0] for item in lines)
        sales = sum(item[1] for item in lines)
        margin = 100 * profit / sales
        record.update({f"{band}_lines": len(lines), f"{band}_sales": sales,
                       f"{band}_profit": profit, f"{band}_margin_pct": round(margin, 2)})
        margins.append(margin)
    record["margin_change_pp"] = round(margins[1] - margins[0], 2)
    results.append(record)

assert all_lines == 319 and results
with (root / "03_Analysis/matched_table_margins.csv").open("w", encoding="utf-8", newline="") as output:
    writer = csv.DictWriter(output, fieldnames=results[0], lineterminator="\n")
    writer.writeheader()
    writer.writerows(results)
covered = sum(r["up_to_20_lines"] + r["above_20_lines"] for r in results)
lower = sum(r["margin_change_pp"] < 0 for r in results)
print(f"{len(results)} of {len(groups)} product-region groups matched; {covered} of {all_lines} lines covered.")
print(f"Higher-discount margin was lower in {lower} matched groups.")
