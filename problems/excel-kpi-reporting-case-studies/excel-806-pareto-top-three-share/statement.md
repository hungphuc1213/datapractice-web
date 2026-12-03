# Pareto: Share of the Top 3 Stores

> Topic: **KPI Reporting & Business Case Studies** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **BrewBox**, a (fictional) coffee brand with a subscription web shop and 8 stores. The leadership team reviews a KPI pack every month; you build its formulas. How concentrated is store revenue? The board wants the share of the three biggest stores.

## Data

**Sheet `stores`** — 8 stores in rows 2-9

| Column | Name | Type | Description |
|---|---|---|---|
| A | `store` | text | Store name |
| B | `region` | text | North, Central or South |
| C | `revenue` | number (2 decimals) | Revenue this year (USD) |
| D | `target` | number (2 decimals) | Revenue target this year (USD) |
| E | `cost` | number (2 decimals) | Operating cost this year (USD) |
| F | `last_year_revenue` | number (2 decimals) | Revenue last year (blank = store opened this year) |

## Answer sheet

Fill the highlighted cells **A2:C2** of the `Answer` sheet with formulas. Row 1 already holds the labels.

## Requirements

- `top3_revenue` = the **three largest** revenues (`LARGE(range, k)` for k = 1, 2, 3), wherever they are in the list.
- `top3_share` = `top3_revenue` ÷ `total_revenue`.
- Round the share to **4 decimals**.

## Output

Answer table (range A1:C2), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `top3_revenue` | Revenue of the 3 biggest stores |
| 2 | `total_revenue` | Revenue of all stores |
| 3 | `top3_share` | top3_revenue ÷ total_revenue, 4 decimals |

**Row order:** One row (row 2).

## Example output on the sample data (1/1 rows)

| top3_revenue | total_revenue | top3_share |
|---|---|---|
| 493000 | 1084000 | 0.4548 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `LARGE` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
