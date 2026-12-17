# Monthly Revenue with DATE_TRUNC

> Course: **SQL Fundamentals** · Topic: **Date & Time Functions** · Difficulty: **easy** · Dialect: **PostgreSQL**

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
- `month_start`: first day of the month of `ordered_at`, type **DATE** (e.g. `2026-01-01`).
- `orders`: number of completed orders; `revenue`: sum of `amount`.
- The data spans a year boundary: December 2025 and January 2026 are different months.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `month_start` | first day of the month (DATE) |
| 2 | `orders` | completed orders |
| 3 | `revenue` | sum of amount |

**Sorting:** By `month_start` ascending.

## Example output on the sample data (3/3 rows)

| month_start | orders | revenue |
|---|---|---|
| 2025-11-01 | 1 | 65000 |
| 2025-12-01 | 9 | 665000 |
| 2026-01-01 | 7 | 590000 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
