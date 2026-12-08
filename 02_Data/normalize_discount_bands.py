"""Normalize the display label for each discount band.

The cleaned export contained a mis-encoded dash in ``Discount Band``.
The numeric ``Discount`` column is the source of truth, so this script
rebuilds the label and leaves every other field unchanged.

Run from the repository root:

    python 02_Data/normalize_discount_bands.py
"""
import csv
from collections import Counter
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "02_Data/Cleaned/02_cleaned_dataset.csv"


def band(discount: Decimal) -> str:
    """Return the label used in the published discount tables."""
    if discount == 0:
        return "0%"
    if discount <= Decimal("0.10"):
        return ">0-10%"
    if discount <= Decimal("0.20"):
        return ">10-20%"
    if discount <= Decimal("0.40"):
        return ">20-40%"
    return ">40%"


def main() -> None:
    with PATH.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        fieldnames = reader.fieldnames
        rows = list(reader)

    assert fieldnames is not None
    assert len(rows) == 9994

    for row in rows:
        row["Discount Band"] = band(Decimal(row["Discount"]))

    with PATH.open("w", encoding="utf-8-sig", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    counts = Counter(row["Discount Band"] for row in rows)
    print(f"Normalized {len(rows):,} rows: {dict(sorted(counts.items()))}")


if __name__ == "__main__":
    main()
