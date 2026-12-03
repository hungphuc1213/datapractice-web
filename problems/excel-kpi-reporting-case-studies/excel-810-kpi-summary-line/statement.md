# One-line KPI Summary (Case Study)

> Topic: **KPI Reporting & Business Case Studies** · Difficulty: **hard** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **BrewBox**, a (fictional) coffee brand with a subscription web shop and 8 stores. The leadership team reviews a KPI pack every month; you build its formulas. The CEO's one-line summary of the year: total, last quarter, best month and the year's conversion rate.

## Data

**Sheet `monthly`** — 12 months in rows 2-13

| Column | Name | Type | Description |
|---|---|---|---|
| A | `month` | date | First day of the month (2026) |
| B | `visitors` | number (integer) | Web-shop visitors |
| C | `orders` | number (integer) | Web-shop orders |
| D | `revenue` | number (2 decimals) | Web-shop revenue (USD) |
| E | `marketing_cost` | number (2 decimals) | Online marketing spend (USD) |
| F | `new_customers` | number (integer) | New subscribers acquired |
| G | `active_start` | number (integer) | Subscribers at the start of the month |
| H | `churned` | number (integer) | Subscribers who cancelled during the month |

## Answer sheet

Fill the highlighted cells **A2:D2** of the `Answer` sheet with formulas. Row 1 already holds the labels.

## Requirements

- `q4_revenue` = October to December, rows **11-13**.
- `best_month` = the **month** (column A) of the highest revenue: `INDEX(months, MATCH(MAX(revenue), revenue, 0))`.
- `year_conversion` = total orders ÷ total visitors (weighted), not the average of the monthly rates.

## Output

Answer table (range A1:D2), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `total_revenue` | Revenue of the 12 months |
| 2 | `q4_revenue` | Revenue of October-December (rows 11-13) |
| 3 | `best_month` | Month with the highest revenue |
| 4 | `year_conversion` | Total orders ÷ total visitors, 4 decimals |

**Row order:** One row (row 2).

## Example output on the sample data (1/1 rows)

| total_revenue | q4_revenue | best_month | year_conversion |
|---|---|---|---|
| 214295.88 | 35880.85 | 2026-01-01 | 0.0234 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `INDEX`, `MATCH`, `MAX` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
