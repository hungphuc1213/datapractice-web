# One Query, Three Breakdowns

> Course: **Intermediate SQL** · Topic: **Set Operations & Advanced GROUP BY** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at TechZone, a fictional electronics retailer. Every sale, online or in a store, is a row of `sales`; a returned sale keeps its row with `returned = true`. The dashboard needs revenue by channel, by region and the total, from a single query.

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

- Only sales that were **not returned**.
- Use `GROUPING SETS ((channel), (region), ())`.
- `breakdown`: `'channel'`, `'region'` or `'total'`; `value`: the channel or region name, or `'All'` on the total row.
- `revenue`: sum of amount; `sales`: number of sales.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `breakdown` | channel / region / total |
| 2 | `value` | channel or region name, or 'All' |
| 3 | `revenue` | sum of amount |
| 4 | `sales` | number of sales |

**Sorting:** By `breakdown`, then `value` ascending.

## Example output on the sample data (6/6 rows)

| breakdown | value | revenue | sales |
|---|---|---|---|
| channel | online | 78500000 | 10 |
| channel | store | 92500000 | 9 |
| region | Central | 55750000 | 5 |
| region | North | 23000000 | 5 |
| region | South | 92250000 | 9 |
| total | All | 171000000 | 19 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
