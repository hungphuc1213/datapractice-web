# Month-over-Month Growth

> Topic: **KPI Reporting & Business Case Studies** · Difficulty: **easy** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **BrewBox**, a (fictional) coffee brand with a subscription web shop and 8 stores. The leadership team reviews a KPI pack every month; you build its formulas. Is the web shop growing? Compare each month with the one before.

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

Fill the highlighted cells **A2:B12** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per month **from February** (January has no previous month): Answer row 2 = `monthly` row 3 (February), and so on.

## Requirements

- Growth = current ÷ **previous** − 1 (the base is the previous month).
- The previous month is the **row above** (relative reference), not a fixed month.
- Round to **4 decimals**.

## Output

Answer table (range A1:B12), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `month` | Months 2 to 12 (`monthly!A3`…) |
| 2 | `mom_growth` | revenue ÷ previous month's revenue − 1, 4 decimals |

**Row order:** February to December.

## Example output on the sample data (11/11 rows)

| month | mom_growth |
|---|---|
| 2026-02-01 | 0.3774 |
| 2026-03-01 | 1.5938 |
| 2026-04-01 | -0.3434 |
| 2026-05-01 | -0.3242 |
| 2026-06-01 | 1.2396 |
| 2026-07-01 | -0.0829 |
| 2026-08-01 | 0.2765 |
| 2026-09-01 | -0.7762 |
| 2026-10-01 | 4.4779 |
| 2026-11-01 | -0.8202 |
| 2026-12-01 | 0.8753 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `ROUND` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
