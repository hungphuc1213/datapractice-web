# Subscriber Churn and Net Change

> Topic: **KPI Reporting & Business Case Studies** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **BrewBox**, a (fictional) coffee brand with a subscription web shop and 8 stores. The leadership team reviews a KPI pack every month; you build its formulas. The subscription business lives or dies by churn: how many subscribers leave each month.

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

Fill the highlighted cells **A2:D13** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per month, in the order of the `monthly` sheet; `month` is a reference to `monthly!A2`, `monthly!A3`…

## Requirements

- `churn_rate` = `churned` ÷ `active_start` (the base is the start of the month).
- `net_change` = `new_customers` − `churned`.
- `customers_end` = `active_start` + `new_customers` − `churned`.

## Output

Answer table (range A1:D13), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `month` | `month` of the same row of `monthly` |
| 2 | `churn_rate` | churned ÷ active_start, 4 decimals |
| 3 | `net_change` | new_customers − churned |
| 4 | `customers_end` | active_start + new_customers − churned |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (12/12 rows)

| month | churn_rate | net_change | customers_end |
|---|---|---|---|
| 2026-01-01 | 0.0469 | 111 | 1519 |
| 2026-02-01 | 0.0507 | 90 | 1609 |
| 2026-03-01 | 0.0447 | 115 | 1724 |
| 2026-04-01 | 0.0516 | 80 | 1804 |
| 2026-05-01 | 0.0344 | 148 | 1952 |
| 2026-06-01 | 0.042 | 14 | 1966 |
| 2026-07-01 | 0.0824 | -7 | 1959 |
| 2026-08-01 | 0.0817 | -37 | 1922 |
| 2026-09-01 | 0.0323 | 59 | 1981 |
| 2026-10-01 | 0.0772 | 21 | 2002 |
| 2026-11-01 | 0.0654 | 27 | 2029 |
| 2026-12-01 | 0.0715 | -44 | 1985 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `ROUND` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
