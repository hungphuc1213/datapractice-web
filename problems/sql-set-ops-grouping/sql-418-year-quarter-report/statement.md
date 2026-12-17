# Year and Quarter Report

> Course: **Intermediate SQL** · Topic: **Set Operations & Advanced GROUP BY** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at TechZone, a fictional electronics retailer. Every sale, online or in a store, is a row of `sales`; a returned sale keeps its row with `returned = true`. The board report shows revenue per quarter, a subtotal per year and the total of the whole period.

## Data

**`sales`**

| Column | Type | Description |
|---|---|---|
| `sale_id` | INTEGER | sale id |
| `sale_date` | DATE | date of the sale |
| `customer_id` | INTEGER | customer |
| `region` | TEXT | 'North', 'Central' or 'South' |
| `channel` | TEXT | 'online' or 'store' |
| `category` | TEXT | product category |
| `amount` | INTEGER | sale value (VND) |
| `returned` | BOOLEAN | true when the goods were returned |

## Requirements

- Only sales **not returned**.
- `period`: `'2025-Q3'` style for quarter rows, `'2025 total'` for year rows and `'Grand total'` for the last row.
- `revenue`: sum of amount; `share_pct`: revenue / revenue of the whole period × 100, rounded to 1 decimal.
- Use `ROLLUP (year, quarter)` where year and quarter come from `EXTRACT`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `period` | YYYY-Qn / YYYY total / Grand total |
| 2 | `revenue` | sum of amount |
| 3 | `share_pct` | % of the whole period, 1 decimal |

**Sorting:** By year, the quarters of the year then its total; the grand total last (`ORDER BY g_yr, yr, g_qtr, qtr`).

## Example output on the sample data (7/7 rows)

| period | revenue | share_pct |
|---|---|---|
| 2025-Q2 | 31500000 | 18.4 |
| 2025-Q3 | 34250000 | 20 |
| 2025-Q4 | 65000000 | 38 |
| 2025 total | 130750000 | 76.5 |
| 2026-Q1 | 40250000 | 23.5 |
| 2026 total | 40250000 | 23.5 |
| Grand total | 171000000 | 100 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
