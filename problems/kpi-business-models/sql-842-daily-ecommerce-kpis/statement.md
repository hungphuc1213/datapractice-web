# Daily E-commerce KPIs

> Course: **KPI Metrics** · Topic: **KPIs by Business Model** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at ShopNest, a fictional online marketplace. Every morning the commercial team reviews yesterday's headline e-commerce KPIs.

## Data

**`daily_traffic`**

| Column | Type | Description |
|---|---|---|
| `day` | DATE | calendar day (one row per day) |
| `sessions` | INTEGER | website / app sessions that day |

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | INTEGER | order id |
| `order_date` | DATE | day the order was placed |
| `status` | TEXT | 'completed', 'cancelled' or 'returned' |
| `amount` | INTEGER | order value (VND) |

## Requirements

- Only **completed** orders count towards orders and GMV.
- One row for **every** day of `daily_traffic`, including days without completed orders (orders 0, GMV 0).
- `aov` = GMV / orders, rounded to 0 decimals; NULL when there are no orders.
- `conversion_rate` = orders / sessions × 100, rounded to 2 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `day` | day |
| 2 | `sessions` | sessions |
| 3 | `orders` | completed orders |
| 4 | `gmv` | sum of completed order amounts |
| 5 | `aov` | average order value |
| 6 | `conversion_rate` | orders per 100 sessions |

**Sorting:** By `day` ascending.

## Example output on the sample data (6/6 rows)

| day | sessions | orders | gmv | aov | conversion_rate |
|---|---|---|---|---|---|
| 2026-03-06 | 809 | 6 | 3720000 | 620000 | 0.74 |
| 2026-03-07 | 662 | 6 | 4270000 | 711667 | 0.91 |
| 2026-03-08 | 791 | 6 | 3780000 | 630000 | 0.76 |
| 2026-03-09 | 583 | 0 | 0 | NULL | 0 |
| 2026-03-10 | 425 | 11 | 6840000 | 621818 | 2.59 |
| 2026-03-11 | 422 | 8 | 6240000 | 780000 | 1.9 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
