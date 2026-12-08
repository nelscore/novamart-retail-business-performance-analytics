# Changelog

Dates are ISO (YYYY-MM-DD).

## 2026-12-08
- Added MIT licence, output tests (`tests/test_metrics.py`) and a GitHub Actions workflow.
- Normalized `Discount Band` from the numeric `Discount` column; fixes a mis-encoded dash in the cleaned CSV and every published discount table.
- Added `03_Analysis/make_charts.py` and the published margin chart.
- Added `requirements.txt` for the chart build.

## 2026-12-07
- Matched product-region comparison: 25 groups, 72 of 319 Table lines.
- Reconciled product counts with ID/name pairs: 304 loss-making groups of 1,894.
- Published the portfolio workbook and executive summary.

## 2026-09-10
- Initial build: raw and cleaned data, 22-sheet Excel workbook, data dictionary, QA, KPI definitions, insights, recommendations and dashboards.
