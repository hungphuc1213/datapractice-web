# Last Week's Revenue by Store

> Course: **SQL Fundamentals** · Topic: **Date & Time Functions** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at BrewHub, a fictional coffee chain. Every order placed in a store or for delivery is a row of `orders`; cancelled orders stay in the table with status `'cancelled'`. The weekly report is run on **2026-03-15** and covers the **7 full days before it**: from 2026-03-08 00:00:00 up to (not including) 2026-03-15 00:00:00.

## Data

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | INTEGER | order id |
| `store` | TEXT | store name |
| `channel` | TEXT | 'in_store' or 'delivery' |
| `ordered_at` | TIMESTAMP | date and time the order was placed |
| `delivered_at` | TIMESTAMP | delivery time; NULL for in-store and cancelled orders |
| `status` | TEXT | 'completed' or 'cancelled' |
| `amount` | INTEGER | order value (VND) |

## Requirements

- Only **completed** orders placed in the window `[2026-03-08 00:00:00, 2026-03-15 00:00:00)` count. Mind the orders late in the evening of 2026-03-14: they are inside the window; an order at exactly 2026-03-15 00:00:00 is not.
- `orders`, `revenue` per store; stores without orders in the window do not appear.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `store` | store name |
| 2 | `orders` | completed orders in the window |
| 3 | `revenue` | sum of amount |

**Sorting:** By `revenue` descending, then `store` ascending.

## Example output on the sample data (4/4 rows)

| store | orders | revenue |
|---|---|---|
| Harbor Point | 5 | 305000 |
| Lumora Riverside | 2 | 195000 |
| Lumora Central | 1 | 150000 |
| Brightwater Mall | 1 | 85000 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
