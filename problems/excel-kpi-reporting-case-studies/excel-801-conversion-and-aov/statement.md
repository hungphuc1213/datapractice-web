# Conversion Rate and Average Order Value

> Topic: **KPI Reporting & Business Case Studies** · Difficulty: **easy** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **BrewBox**, a (fictional) coffee brand with a subscription web shop and 8 stores. The leadership team reviews a KPI pack every month; you build its formulas. Page one of the pack: the web-shop funnel, month by month.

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

Fill the highlighted cells **A2:C13** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per month, in the order of the `monthly` sheet; `month` is a reference to `monthly!A2`, `monthly!A3`…

## Requirements

- `conversion` = `orders` ÷ `visitors` (share of visitors who order).
- `aov` (average order value) = `revenue` ÷ `orders`, 2 decimals.
- Round `conversion` to **4 decimals** (it displays as a percentage with 2 decimals).

## Output

Answer table (range A1:C13), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `month` | `month` of the same row of `monthly` |
| 2 | `conversion` | orders ÷ visitors, 4 decimals |
| 3 | `aov` | revenue ÷ orders, 2 decimals |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (12/12 rows)

| month | conversion | aov |
|---|---|---|
| 2026-01-01 | 0.0149 | 29.71 |
| 2026-02-01 | 0.0137 | 24.21 |
| 2026-03-01 | 0.0197 | 29.23 |
| 2026-04-01 | 0.0195 | 21.77 |
| 2026-05-01 | 0.0259 | 28.95 |
| 2026-06-01 | 0.0156 | 19.15 |
| 2026-07-01 | 0.0325 | 25.07 |
| 2026-08-01 | 0.0349 | 26.41 |
| 2026-09-01 | 0.0126 | 18.52 |
| 2026-10-01 | 0.027 | 23.19 |
| 2026-11-01 | 0.033 | 33.27 |
| 2026-12-01 | 0.0325 | 32.64 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `ROUND` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
