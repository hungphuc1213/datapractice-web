# Sales by Day of the Week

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
- `iso_weekday`: ISO day of the week of `ordered_at` (Monday = 1 … Sunday = 7), integer.
- `weekday_name`: English day name without padding, e.g. `Monday`, `Sunday` (`TO_CHAR(..., 'FMDay')`).
- `orders`: completed orders; `avg_amount`: average `amount`, rounded to 0 decimals.
- Only weekdays that have at least one completed order appear.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `iso_weekday` | 1 = Monday … 7 = Sunday |
| 2 | `weekday_name` | English day name |
| 3 | `orders` | completed orders |
| 4 | `avg_amount` | average amount, 0 decimals |

**Sorting:** By `iso_weekday` ascending.

## Example output on the sample data (6/6 rows)

| iso_weekday | weekday_name | orders | avg_amount |
|---|---|---|---|
| 1 | Monday | 5 | 74000 |
| 2 | Tuesday | 4 | 66250 |
| 3 | Wednesday | 2 | 90000 |
| 4 | Thursday | 3 | 73333 |
| 5 | Friday | 4 | 87500 |
| 7 | Sunday | 1 | 35000 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
