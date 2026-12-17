# Region Scorecard with FILTER

> Course: **Intermediate SQL** · Topic: **Set Operations & Advanced GROUP BY** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at TechZone, a fictional electronics retailer. Every sale, online or in a store, is a row of `sales`; a returned sale keeps its row with `returned = true`.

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

- Per region, in one pass over `sales`:
- `net_revenue`: sum of amount of sales **not returned**;
- `online_revenue`: sum of amount of online sales not returned (0 when none);
- `online_share`: online_revenue / net_revenue × 100, rounded to 1 decimal;
- `return_rate`: returned sales / all sales × 100 (counts, not amounts), rounded to 1 decimal.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `region` | region |
| 2 | `net_revenue` | revenue not returned |
| 3 | `online_revenue` | online revenue not returned |
| 4 | `online_share` | % online, 1 decimal |
| 5 | `return_rate` | % of sales returned, 1 decimal |

**Sorting:** By `region` ascending.

## Example output on the sample data (3/3 rows)

| region | net_revenue | online_revenue | online_share | return_rate |
|---|---|---|---|---|
| Central | 68000000 | 45750000 | 67.3 | 27.3 |
| North | 48750000 | 27750000 | 56.9 | 0 |
| South | 58250000 | 50250000 | 86.3 | 0 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
