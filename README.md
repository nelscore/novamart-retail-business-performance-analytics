# NovaMart | Which table discounts deserve a pricing review?

Tables generated $206,966 in sales and lost $17,725 over four years. A category-wide discount cap would be an easy recommendation. This case study checks how often the data supports a fair comparison before proposing one.

[Download the Excel workbook](07_Portfolio/NovaMart_Retail_Analytics.xlsx) · [Inspect the matched comparisons](03_Analysis/matched_table_margins.csv) · [See all 17 subcategories](03_Analysis/10_subcategory_analysis.csv)

## Where the investigation started

NovaMart is a fictional US retailer based on Tableau's [Sample Superstore](https://public.tableau.com/app/resources/sample-data). Its 9,994 order lines cover 5,009 orders from 2014 to 2017. Overall profit was $286,397 on $2.30M in sales. Furniture earned a 2.49% margin. Within Furniture, Chairs earned $26,590 while Tables lost $17,725. That difference made Tables a more specific starting point for a pricing review.

## Does the gap persist for comparable items?

Among Tables, the 72 lines sold at full price earned $13,276. The 129 lines discounted above 20% through 40% lost $19,590. Those totals mix items and regions, so they cannot tell us whether the same item behaved differently.

The follow-up compares the **same product ID, product name and region** wherever there were sales on both sides of a 20% discount. The cutoff follows the existing discount-band report. For each side, margin is total profit divided by total sales. Every matched group has an inspectable row with its line counts, sales and profit.

| Question | Result |
|---|---:|
| Product-region groups with both discount levels | 25 of 174 |
| Table order lines covered by those groups | 72 of 319 (22.6%) |
| Matched groups with a lower margin above 20% discount | 25 of 25 |

For example, the Chromcraft Bull-Nose conference table top in Central earned $111.10 on $653.55 of sales in the lower band (one line). In the higher band it lost $270.13 on $1,176.39 of sales (three lines). That is a margin change from 17.00% to −22.96%. The small counts explain why this item belongs on a review list before anyone changes its price.

**How much repeated evidence is there?** Filter the comparison CSV to groups with at least two lines in each discount band. Only two of the 25 groups remain, both with lower margins in the higher band. Requiring three lines on each side leaves zero groups. That makes the 25 groups useful for selecting cases to inspect, while a blanket pricing rule would rely heavily on one-off sales.

**Decision.** Review these 25 combinations first. For a prospective pilot, compare existing pricing with a revised discount limit on eligible quotes and track total profit, units and quote-to-order conversion. The sample contains completed sales only. Lost quotes, demand after a price change and the reason a discount was offered are unavailable. The other 149 groups lack sales on both sides of the cutoff.

[Discount-band totals](03_Analysis/tables_by_discount.csv) · [All 25 comparisons](03_Analysis/matched_table_margins.csv) · [Matching calculation](03_Analysis/compare_table_margins.py)

## One counting decision that changes the answer

32 product IDs each appear under two names. Preserving the ID/name pair gives **304 loss-making groups out of 1,894**. Combining by ID gives 299 out of 1,862. Both use recorded profit across all four years. The earlier count of 306 included two break-even groups because of floating-point rounding. The reconciliation sums the original decimal values before classifying a loss.

[Product-level results](03_Analysis/08_product_analysis.csv) · [Metric definitions](05_Documentation/05_kpi_definitions.csv)

## Reproduce the numbers

From the repository root, run these Python 3 scripts. They use the standard library and the included cleaned order lines.

```sh
python 05_Documentation/check_product_metrics.py
python 03_Analysis/table_discounts.py
python 03_Analysis/compare_table_margins.py
```

The first script checks product totals against both exports. The next two rebuild the discount breakdown and matched comparison. In Excel, open **18_Dashboard** for the overall figures and **20_Product Dashboard** for product detail. The workbook uses saved summary tables and charts. The matched comparison is published separately as a CSV.
