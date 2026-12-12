# NovaMart | Which table discounts deserve a pricing review?

**[Open the interactive pricing dashboard →](https://nelscore.github.io/work/novamart-lab.html)**

[![NovaMart pricing dashboard with margin by discount and a $17,725 loss on table sales](https://nelscore.github.io/work/novamart-preview.png)](https://nelscore.github.io/work/novamart-lab.html)

Filter 319 order lines by year, region and segment. Compare the same product in the same region, test discount caps under different volume assumptions and export the results. The simulator is a scenario tool. Customer demand after a price change is unknown.

<p>
  <img src="https://img.shields.io/badge/Excel-22--sheet%20workbook-217346?style=flat-square&logo=microsoftexcel&logoColor=white" alt="Excel workbook" />
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.12" />
  <img src="https://img.shields.io/badge/Data-Tableau%20sample-6B7280?style=flat-square" alt="Tableau sample data" />
  <img src="https://img.shields.io/badge/License-MIT-334155?style=flat-square" alt="MIT licence" />
  <a href="https://github.com/nelscore/novamart-retail-business-performance-analytics/actions/workflows/ci.yml"><img src="https://github.com/nelscore/novamart-retail-business-performance-analytics/actions/workflows/ci.yml/badge.svg" alt="CI" /></a>
</p>

**Portfolio:** [Read the full case study →](https://nelscore.github.io/work/novamart.html) · [LinkedIn](https://www.linkedin.com/in/nelsan-analyst/) · [All case studies](https://nelscore.github.io/#work)

> **Decision in 30 seconds.** Tables generated **$206,966** in sales and lost **$17,725** over four years. A blanket discount cap would be easy to announce. Only **25 product-region groups** have sales on both sides of the 20% cutoff, so the defensible first step is to review those 25 cases — then test any pricing policy on a pilot.

![Profit margin by discount band](03_Analysis/figures/tables_discount_margin.png)

## At a glance

| | |
|---|---|
| **Question** | Which Tables discounts deserve a pricing review before changing a policy? |
| **Data** | 9,994 order lines · 5,009 orders · 793 customers · 2014–2017 |
| **Tools** | Excel · Python (standard library) · CSV |
| **Output** | 22-sheet Excel workbook · matched comparison · QA report |
| **Timeline** | September 2026 → December 2026 |
| **Status** | Maintained — output tests + CI |

## The question

NovaMart is a fictional US retailer based on Tableau's [Sample Superstore](https://public.tableau.com/app/resources/sample-data). The business earned **$286,397** on **$2.30M** in sales overall. Furniture earned a 2.49% margin. Inside Furniture, Chairs earned **$26,590** while Tables lost **$17,725** — a specific enough gap to start a pricing review.

The useful question is not "are discounts bad?" It is: **which Table discounts have enough comparable evidence to justify a review?**

## What the data says

Among Tables, the 72 lines sold at full price earned **$13,276**. The 129 lines discounted above 20% through 40% lost **$19,590**. Those totals mix items and regions, so they cannot tell us whether the same item behaved differently.

The follow-up compares the **same product ID, product name and region** wherever there were sales on both sides of a 20% discount. For each side, margin is total profit divided by total sales.

| Check | Result |
|---|---:|
| Product-region groups with both discount levels | **25 of 174** |
| Table order lines covered by those groups | **72 of 319 (22.6%)** |
| Matched groups with a lower margin above 20% discount | **25 of 25** |

For example, the Chromcraft Bull-Nose conference table top in Central earned **$111.10** on $653.55 of sales in the lower band (one line). In the higher band it lost **$270.13** on $1,176.39 of sales (three lines) — a margin change from **17.00% to −22.96%**. The small counts are exactly why this item belongs on a review list before anyone changes its price.

**How much repeated evidence is there?** Filter the comparison CSV to groups with at least two lines in each discount band. Only **two of the 25 groups** remain, both with lower margins in the higher band. Requiring three lines on each side leaves **zero** groups. The 25 groups are therefore a strong way to select cases to inspect; they are not enough to justify a blanket rule.

## The decision

Review these **25 combinations first**. For a prospective pilot, compare existing pricing with a revised discount limit on eligible quotes, then track **total profit, units and quote-to-order conversion**. The sample contains completed sales only. Lost quotes, demand after a price change and the reason a discount was offered are unavailable. The other **149 groups** lack sales on both sides of the cutoff.

## One counting decision that changes the answer

32 product IDs each appear under two names. Preserving the ID/name pair gives **304 loss-making groups out of 1,894**. Combining by ID gives **299 out of 1,862**. Both use recorded profit across all four years. The earlier count of 306 included two break-even groups because of floating-point rounding; the reconciliation sums the original decimal values before classifying a loss.

## How I validated it

- Row, column, revenue, profit, order, customer, unit and AOV totals reconcile to the source: **all PASS** in [`21_final_QA_validation.csv`](05_Documentation/21_final_QA_validation.csv).
- The workbook contains **22 sheets**; no returns are fabricated.
- Product totals are checked against both exports by [`check_product_metrics.py`](05_Documentation/check_product_metrics.py).
- Output tests run in CI: `python -m unittest discover -s tests -v`.
- The cleaned CSV's discount-band labels were normalized from the numeric `Discount` column (UTF-8) so the published tables no longer contain a mis-encoded dash.

## Repository map

| Path | Contents |
|---|---|
| [`02_Data/Cleaned/`](02_Data/Cleaned/) | Cleaned 9,994-line dataset and band normalizer |
| [`03_Analysis/`](03_Analysis/) | Aggregate CSVs, matching scripts, published chart |
| [`04_Excel_Dashboard/`](04_Excel_Dashboard/) | 22-sheet Excel workbook |
| [`05_Documentation/`](05_Documentation/) | Data dictionary, QA, KPI definitions, reconciliation |
| [`06_Insights/`](06_Insights/) | Business insights and recommendations |
| [`07_Portfolio/`](07_Portfolio/) | Case-study PDF and portfolio workbook |
| [`tests/`](tests/) | Output checks used by CI |
| [`.github/workflows/ci.yml`](.github/workflows/ci.yml) | GitHub Actions test run |

## Reproduce

From the repository root, run these Python 3 scripts. They use the standard library and the included cleaned order lines.

```sh
python 02_Data/normalize_discount_bands.py
python 05_Documentation/check_product_metrics.py
python 03_Analysis/table_discounts.py
python 03_Analysis/compare_table_margins.py
python 03_Analysis/make_charts.py
python -m unittest discover -s tests -v
```

The first script rebuilds the discount labels; the next two rebuild the discount breakdown and matched comparison. The chart script regenerates the figure above. In Excel, open **18_Dashboard** for the overall figures and **20_Product Dashboard** for product detail. The workbook uses saved summary tables and charts. The matched comparison is published separately as a CSV.

## Maintenance

See [`CHANGELOG.md`](CHANGELOG.md) for the dated build history: initial data and dashboard work in **September 2026**, product reconciliation and pricing review in **December 2026**, and the reproducibility/CI refresh in **December 2026**.

## Limitations and next steps

- Completed sales only: lost quotes and post-price-change demand are unobserved.
- Matched groups are thin: two groups have at least two lines on each side; none have three.
- The sample is a teaching dataset, not a live pricing system.
- Next: add a quote-level pilot design with conversion and margin guardrails; extend the comparison to customer segment and region interactions.

## Data and licence

The dataset is Tableau's fictional Sample Superstore, derived from the public sample. Source credit is included in the workbook and documentation. Code is released under the [MIT licence](LICENSE); the cleaned data is included for reproducibility and remains subject to the source terms.

---

**Author:** [Nelsan Meher](https://www.linkedin.com/in/nelsan-analyst/) · Data analyst, B.Tech CS 2026 · [Portfolio](https://nelscore.github.io/) · [GitHub](https://github.com/nelscore)
