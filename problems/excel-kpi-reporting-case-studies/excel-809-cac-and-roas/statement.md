# CAC, ROAS and the Scale Decision

> Topic: **KPI Reporting & Business Case Studies** · Difficulty: **hard** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **BrewBox**, a (fictional) coffee brand with a subscription web shop and 8 stores. The leadership team reviews a KPI pack every month; you build its formulas. Marketing asks for a bigger budget. The rule: scale only in months where acquisition is cheap enough **and** the return is high enough.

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

**Sheet `settings`** — one row (row 2)

| Column | Name | Type | Description |
|---|---|---|---|
| A | `target_margin` | number | Healthy store margin (0.25 = 25%) |
| B | `max_cac` | number (2 decimals) | Highest acceptable cost per new customer (USD) |
| C | `min_roas` | number (2 decimals) | Lowest acceptable revenue per USD of marketing |

## Answer sheet

Fill the highlighted cells **A2:D13** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per month, in the order of the `monthly` sheet; `month` is a reference to `monthly!A2`, `monthly!A3`…

## Requirements

- `cac` (customer acquisition cost) = `marketing_cost` ÷ **`new_customers`**.
- `roas` (return on ad spend) = `revenue` ÷ `marketing_cost`.
- `"Scale"` only when **both** `cac` <= `settings!$B$2` **and** `roas` >= `settings!$C$2`.

## Output

Answer table (range A1:D13), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `month` | `month` of the same row of `monthly` |
| 2 | `cac` | marketing_cost ÷ new_customers, 2 decimals |
| 3 | `roas` | revenue ÷ marketing_cost, 2 decimals |
| 4 | `decision` | "Scale" when CAC <= max_cac AND ROAS >= min_roas, else "Fix" |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (12/12 rows)

| month | cac | roas | decision |
|---|---|---|---|
| 2026-01-01 | 71.73 | 3.38 | Fix |
| 2026-02-01 | 14.47 | 5.03 | Scale |
| 2026-03-01 | 27.02 | 6.23 | Scale |
| 2026-04-01 | 55.49 | 3.59 | Fix |
| 2026-05-01 | 50.79 | 2.22 | Fix |
| 2026-06-01 | 26.62 | 3.49 | Scale |
| 2026-07-01 | 49.7 | 1.26 | Fix |
| 2026-08-01 | 93 | 1.29 | Fix |
| 2026-09-01 | 18.67 | 4.47 | Scale |
| 2026-10-01 | 58.84 | 1.37 | Fix |
| 2026-11-01 | 41.66 | 2.26 | Fix |
| 2026-12-01 | 27.83 | 1.93 | Fix |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `AND`, `ROUND` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
