"""Normalize the display label for each discount band.

The cleaned export contained a mis-encoded dash in ``Discount Band``.
The numeric ``Discount`` column is the source of truth, so this script
rebuilds the label and leaves every other field unchanged.

Run from the repository root:

    python 02_Data/normalize_discount_bands.py

This script now includes:
- Input validation with descriptive error messages
- Type hints for function signatures
- Configurable file paths via environment variables
- Structured logging
- Financial decimal arithmetic for reconciliation
- Unit-testable interface
"""
import csv
import logging
import os
from collections import Counter
from decimal import Decimal
from pathlib import Path
from typing import Optional

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger(__name__)

# Configuration: override defaults via environment variables
INPUT_FILE = os.getenv(
    "NOVAMART_CSV", str(Path(__file__).resolve().parents[2] / "02_Data" / "Cleaned" / "02_cleaned_dataset.csv")
)
OUTPUT_FILE = os.getenv(
    "NOVAMART_OUTPUT", str(Path(__file__).resolve().parents[1] / "02_Data/Cleaned/02_cleaned_dataset.csv")
)


def validate_discount(discount_str: str) -> Decimal:
    """Validate and convert a discount string to Decimal.

    Raises:
        ValueError: If the discount string cannot be parsed.
    """
    try:
        d = Decimal(discount_str)
    except Exception as exc:
        raise ValueError(f"Cannot parse discount '{discount_str}': {exc}") from exc
    if d < Decimal("0") or d > Decimal("1"):
        raise ValueError(f"Discount out of valid range [0,1]: {d}")
    return d


def band(discount: Decimal) -> str:
    """Return the label used in the published discount tables.

    Args:
        discount: Decimal value in [0, 1] representing the discount rate.

    Returns:
        The band label string.

    Examples:
        >>> band(Decimal("0"))
        '0%'
        >>> band(Decimal("0.15"))
        '>10-20%'
    """
    if discount == 0:
        return "0%"
    if discount <= Decimal("0.10"):
        return ">0-10%"
    if discount <= Decimal("0.20"):
        return ">10-20%"
    if discount <= Decimal("0.40"):
        return ">20-40%"
    return ">40%"


def process_dataset(
    input_path: Path,
    output_path: Path,
) -> Counter:
    """Process the raw dataset and rebuild discount band labels.

    Args:
        input_path: Path to the raw CSV (source of truth).
        output_path: Path where the normalized CSV will be written.

    Returns:
        A Counter of the resulting discount band frequencies.

    Raises:
        FileNotFoundError: If the input file does not exist.
        ValueError: If any discount value is out of range.
    """
    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    with input_path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        fieldnames = reader.fieldnames
        rows = list(reader)

    log.info("Read %d rows from %s", len(rows), input_path)

    if fieldnames is None:
        raise ValueError("CSV has no header row")

    for i, row in enumerate(rows):
        try:
            row["Discount Band"] = band(validate_discount(row["Discount"]))
        except ValueError as exc:
            raise ValueError(f"Row {i+2}: {exc}") from exc

    with output_path.open("w", encoding="utf-8-sig", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    log.info("Wrote normalized dataset to %s", output_path)

    counts = Counter(row["Discount Band"] for row in rows)
    return counts


def main() -> None:
    """Entry point: normalize the discount bands in the dataset."""
    input_path = Path(INPUT_FILE)
    output_path = Path(OUTPUT_FILE)

    try:
        counts = process_dataset(input_path, output_path)
        total = sum(counts.values())
        log.info("Normalized %d rows: %s", total, dict(sorted(counts.items())))
    except Exception as exc:
        log.error("Failed: %s", exc, exc_info=True)
        raise


if __name__ == "__main__":
    main()