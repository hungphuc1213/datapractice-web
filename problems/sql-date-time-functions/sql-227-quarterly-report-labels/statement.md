# Quarterly Report Labels

> Course: **SQL Fundamentals** · Topic: **Date & Time Functions** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at BrewHub, a fictional coffee chain. Every order placed in a store or for delivery is a row of `orders`; cancelled orders stay in the table with status `'cancelled'`. The finance deck labels periods like `2025-Q4`.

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
- `quarter_label`: year and quarter of `ordered_at` in the form `YYYY-Qn`, e.g. `2025-Q4`, `2026-Q1` (`TO_CHAR(ordered_at, 'YYYY-"Q"Q')`).
- `first_day`: first day of the quarter, type DATE.
- `orders`, `revenue` per quarter.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `quarter_label` | YYYY-Qn |
| 2 | `first_day` | first day of the quarter |
| 3 | `orders` | completed orders |
| 4 | `revenue` | sum of amount |

**Sorting:** By `first_day` ascending.

## Example output on the sample data (4/4 rows)

| quarter_label | first_day | orders | revenue |
|---|---|---|---|
| 2025-Q3 | 2025-07-01 | 3 | 220000 |
| 2025-Q4 | 2025-10-01 | 9 | 610000 |
| 2026-Q1 | 2026-01-01 | 6 | 505000 |
| 2026-Q2 | 2026-04-01 | 1 | 85000 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
