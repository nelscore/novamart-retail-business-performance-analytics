# NovaMart Retail Business Performance Analytics

I analyzed 9,994 retail order lines in Excel to see which products drove sales and which lost money. Across 1,894 product ID/name pairs, 304 recorded a loss over 2014–2017. The 20 highest-selling products accounted for 16.9% of revenue.

[Open the Excel workbook](07_Portfolio/NovaMart_Retail_Analytics.xlsx) · [Review product profitability](03_Analysis/08_product_analysis.csv) · [Check revenue concentration](03_Analysis/14_product_pareto.csv)

> **Portfolio Case Study:** NovaMart Retail is a fictional business scenario created for analytical and portfolio demonstration purposes.

## How to check the findings

A row represents one order line. Count distinct order IDs for the 5,009 orders. For products, group by both ID and name: 32 of the 1,862 IDs each appear under two names. Preserve those names until a product master can resolve the ambiguity. Sum recorded profit at source precision before classifying a group as loss-making. Grouping by ID alone gives 299 loss-making IDs. The top-20 revenue share uses the ID/name grouping.

Run `python 05_Documentation/check_product_metrics.py` from the repository root to repeat the calculation against the published order lines and check both product exports. The workbook contains saved summary tables and charts. Editing an order line does not refresh the published summaries.

**First management decision:** Investigate Tables first. This subcategory recorded $206,966 in sales and a $17,725 loss (−8.6% margin). The 129 lines discounted above 20% through 40% accounted for $19,590 in losses, while 72 undiscounted lines generated $13,276 in profit. Compare like-for-like items and regions before testing a targeted pricing change. Track both units and total profit. [Table discount breakdown](03_Analysis/tables_by_discount.csv) · [Rebuild the breakdown](03_Analysis/table_discounts.py). The historical comparison alone cannot predict savings.

## Business Problem

Retail management needs a clear view of sales performance, profitability, product and category contribution, customer behavior, regional performance, and discount economics.

This project transforms retail transaction data into a structured decision-support view for management, evaluating revenue growth alongside profitability, concentration, customer and product contribution, regional differences, and discount-related economics.

## Objectives

- Establish a reliable data-quality and cleaning workflow.
- Develop a consistent KPI layer for business reporting.
- Analyze sales and profit performance over time.
- Identify important product, category, subcategory, customer, and regional patterns.
- Evaluate discount bands and their relationship with profitability.
- Apply Pareto analysis to understand revenue concentration.
- Translate analytical findings into actionable business recommendations.
- Validate analytical outputs before presenting business conclusions.

## Data Source

The project uses Tableau's **Sample Superstore — Superstore Sales** dataset as the underlying source data.

Tableau provides Superstore as sample data representing a fictitious retail company.

**Official Source:**  
https://public.tableau.com/app/resources/sample-data

The original source dataset is not redistributed in this public repository. Reproduction should begin by obtaining the dataset directly from the official Tableau source.

## Tools & Technologies

- **Microsoft Excel** — data cleaning, validation, summary tables, KPI analysis, and dashboarding
- **CSV** — structured analytical outputs
- **GitHub** — project versioning, documentation, and portfolio presentation

## Key KPIs

The project defines and validates KPIs including:

- Total Revenue
- Total Profit
- Profit Margin %
- Orders
- Units Sold
- Customers
- Average Order Value (AOV)
- Average Discount
- Repeat Purchase Rate
- Revenue per Customer
- YoY Revenue Growth
- YoY Profit Growth
- Product Margin %
- Revenue Contribution %
- Cumulative Revenue % for Pareto analysis

## Analysis Performed

### Executive & Growth Analysis

- Revenue, profit, orders, units, customers, margin, and AOV
- Year-over-year revenue, profit, order, and customer growth
- Monthly performance trends

### Product & Category Analysis

- Product-level revenue and profitability
- Category and subcategory performance
- Revenue contribution and margin comparison
- Loss-making product identification
- Product Pareto concentration analysis

### Customer Analysis

- Customer revenue and profitability patterns
- Customer contribution and concentration
- Customer Pareto analysis
- Repeat-purchase metrics

### Regional Analysis

- Regional revenue and profitability comparison
- Regional margin differences
- Identification of high-scale and weaker-margin regions

### Discount Analysis

- Revenue, profit, orders, units, and margin by discount band
- Comparison of profitability across discount levels
- Descriptive assessment of discount economics

### Returns Analysis

Return analysis was considered in the project scope. However, the supplied source dataset does not contain return fields.

Therefore, return KPIs are **not fabricated** and are not presented as calculated results.

## Key Business Insights

Based on the validated analytical outputs:

- Approximately **$2.30M revenue** was generated across **5,009 orders and 793 customers**.
- Overall profit is approximately **$286.4K at a 12.47% margin**.
- **Technology** is the leading revenue category, contributing approximately **36.4% of total revenue**.
- **Technology** also leads total profit.
- **Furniture** has the weakest category margin at approximately **2.5%**, indicating potential margin pressure.
- The **West** region leads revenue, while **Central** has the weakest reported regional margin.
- The top 20 products contribute approximately **16.9% of revenue**, showing meaningful product concentration.
- The top 20 customers contribute approximately **11.5% of revenue**, indicating measurable customer concentration.
- **304 of 1,894 product ID/name pairs** are loss-making in aggregate, highlighting the need for product-level economic review.
- The **0% discount band** has the highest observed profit and margin in the supplied analysis. This is a descriptive association and does not establish causal impact.

## Business Recommendations

- Prioritize profitable growth rather than revenue growth alone.
- Protect availability and economics of high-contribution Technology products.
- Review Furniture product mix, pricing, discounting, and fulfillment economics.
- Investigate regional mix and discount patterns in weaker-margin areas.
- Monitor high-contribution products and customers to manage concentration risk.
- Review loss-making products for pricing, discount, and fulfillment economics.
- Use controlled tests before concluding that a specific discount level causes better profitability.
- Integrate actual returns data in a production environment before making return-related decisions.

## Excel dashboard

The project includes an Excel-based dashboard covering:

- Executive KPIs
- Sales Performance
- Product Performance
- Customer Analysis
- Profitability & Discount Analysis
- Regional Performance
- Business Insights

[Read the portfolio case study (PDF)](07_Portfolio/portfolio_case_study.pdf).

## Repository Structure

```text
01_Project_Control/     Project purpose, workflow, and analytical principles
02_Data/                Data documentation, source information, and datasets
03_Analysis/            Validated analytical outputs and advanced analysis
04_Excel_Dashboard/     Dashboard documentation
05_Documentation/       Data dictionary, QA, KPI definitions, and documentation
06_Insights/            Business insights and recommendations
07_Portfolio/           Portfolio-ready summaries, case study, and dashboard materials
```
