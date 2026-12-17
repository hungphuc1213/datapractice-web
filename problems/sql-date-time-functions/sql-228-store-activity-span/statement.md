# Store Activity Span

> Course: **SQL Fundamentals** · Topic: **Date & Time Functions** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at BrewHub, a fictional coffee chain. Every order placed in a store or for delivery is a row of `orders`; cancelled orders stay in the table with status `'cancelled'`.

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

- Only **completed** orders count.
- Per store: `first_day` and `last_day` = first and last calendar day (DATE) with a completed order.
- `span_days`: number of calendar days from `first_day` to `last_day` **counting both ends** (same day → 1).
- `active_days`: number of different days with at least one completed order.
- `orders_per_active_day`: completed orders / active_days, rounded to 2 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `store` | store name |
| 2 | `first_day` | first day with an order |
| 3 | `last_day` | last day with an order |
| 4 | `span_days` | days from first to last, both included |
| 5 | `active_days` | distinct days with orders |
| 6 | `orders_per_active_day` | orders / active_days, 2 decimals |

**Sorting:** By `store` ascending.

## Example output on the sample data (4/4 rows)

| store | first_day | last_day | span_days | active_days | orders_per_active_day |
|---|---|---|---|---|---|
| Brightwater Mall | 2025-12-02 | 2026-01-30 | 60 | 5 | 1 |
| Harbor Point | 2025-11-20 | 2026-01-11 | 53 | 6 | 1.17 |
| Lumora Central | 2025-12-01 | 2025-12-30 | 30 | 4 | 1 |
| Lumora Riverside | 2025-12-19 | 2026-01-22 | 35 | 3 | 1 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
