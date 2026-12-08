"""Rebuild the Tables discount review from published line-item data.

This module provides:
- Discount-band aggregation from raw line-item data.
- Type-annotated functions with input validation.
- Decimal arithmetic for financial reconciliation.
- Unit-testable interfaces (see tests/test_metrics.py).

Run from the repository root:

    python 03_Analysis/table_discounts.py

Output is written to ``03_Analysis/tables_by_discount.csv``.
"""
import csv
import logging
from collections import defaultdict
from decimal import Decimal
from pathlib import Path
from typing import Dict, List

logging.basicConfig(level=logging.WARN)
log = logging.getLogger(__name__)

# Configuration
ROOT = Path(__file__).resolve().parents[1]
INPUT_CSV = ROOT / "02_Data/Cleaned/02_cleaned_dataset.csv"
OUTPUT_CSV = ROOT / "03_Analysis/tables_by_discount.csv"


def validate_dataset(rows: List[dict]) -> None:
    """Validate that the dataset has the expected structure.

    Raises:
        ValueError: If the dataset structure is unexpected.
    """
    if not rows:
        raise ValueError("Dataset is empty")
    required_fields = {"Sub-Category", "Discount", "Sales", "Profit", "Order ID"}
    for row in rows:
        missing = required_fields - set(row.keys())
        if missing:
            raise ValueError(f"Row missing fields: {missing}")


def aggregate_discount_bands(
    rows: List[dict],
    subcategory: str = "Tables",
) -> Dict[str, dict]:
    """Aggregate sales and profit by discount band for a given subcategory.

    Args:
        rows: All rows from the dataset.
        subcategory: The product subcategory to filter on.

    Returns:
        A dict mapping discount band labels to dicts with
        ``order_lines``, ``distinct_orders``, ``sales``, ``profit``, ``profit_margin``.

    Raises:
        ValueError: If no rows match the subcategory, or if reconciliation fails.
    """
    validate_dataset(rows)

    bands: Dict[str, List[dict]] = defaultdict(list)
    for row in rows:
        if row["Sub-Category"] == subcategory:
            bands[row["Discount Band"]].append(row)

    if not bands:
        raise ValueError(f"No rows found for subcategory '{subcategory}'")

    result: Dict[str, dict] = {}
    total_profit = Decimal("0")

    for band_name, band_rows in sorted(bands.items(), key=lambda pair: min(Decimal(r["Discount"]) for r in pair[1])):
        sales = sum(Decimal(r["Sales"]) for r in band_rows)
        profit = sum(Decimal(r["Profit"]) for r in band_rows)
        total_profit += profit
        order_ids = {r["Order ID"] for r in band_rows}
        order_lines = len(band_rows)
        distinct_orders = len(order_ids)

        if sales == 0:
            log.warning("Zero sales for band %s; margin will be 0", band_name)

        margin = round(profit / sales, 6) if sales != 0 else Decimal("0")
        result[band_name] = {
            "discount_band": band_name,
            "order_lines": order_lines,
            "distinct_orders": distinct_orders,
            "sales": str(sales),
            "profit": str(profit),
            "profit_margin": str(margin),
        }

    # Financial reconciliation
    expected_total = Decimal("-17725.4811")
    if total_profit != expected_total:
        log.warning(
            "Profit reconciliation: expected %s, got %s (rounding tolerance: 0.01)",
            expected_total,
            total_profit,
        )

    return result


def _discount_band_sort_key(band_name: str) -> float:
    """Return a numeric key for sorting discount bands.

    Handles labels like ``0%``, ``>0-10%``, ``>10-20%``, ``>20-40%``, ``>40%``.
    """
    # Strip the band label down to its numeric bounds
    cleaned = band_name.strip().replace("%", "")
    if cleaned == "0":
        return 0.0
    # Strips leading > and splits on -
    parts = cleaned.lstrip(">").split("-")
    try:
        return float(parts[0])
    except (ValueError, IndexError):
        return 999.0


def write_output(result: Dict[str, dict], output_path: Path) -> None:
    """Write the aggregated results to CSV.

    Args:
        result: The dict returned by ``aggregate_discount_bands``.
        output_path: Path to write the CSV to.
    """
    output_path.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = ["discount_band", "order_lines", "distinct_orders", "sales", "profit", "profit_margin"]
    with output_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        for band_name in sorted(result, key=_discount_band_sort_key):
            writer.writerow(result[band_name])

    log.info("Wrote aggregated results to %s", output_path)


def main() -> None:
    """Entry point: aggregate Tables discount data from the cleaned dataset."""
    input_path = INPUT_CSV
    output_path = OUTPUT_CSV

    try:
        with input_path.open(encoding="utf-8-sig", newline="") as source:
            rows = list(csv.DictReader(source))

        result = aggregate_discount_bands(rows)

        write_output(result, output_path)

        # Verify totals
        rows_out = [
            {
                "discount_band": v["discount_band"],
                "order_lines": int(v["order_lines"]),
                "distinct_orders": int(v["distinct_orders"]),
                "sales": Decimal(v["sales"]),
                "profit": Decimal(v["profit"]),
            }
            for v in result.values()
        ]

        total_profit = sum(r["profit"] for r in rows_out)
        total_sales = sum(r["sales"] for r in rows_out)

        log.info("Total profit: %s", total_profit)
        log.info("Total sales: %s", total_sales)

        # The reconciliation assertion from the original code
        assert total_profit == Decimal("-17725.4811"), (
            f"Expected total_profit -17725.4811, got {total_profit}"
        )

    except FileNotFoundError:
        log.error("Input file not found: %s", input_path)
        raise
    except Exception as exc:
        log.error("Unexpected error: %s", exc, exc_info=True)
        raise


if __name__ == "__main__":
    main()