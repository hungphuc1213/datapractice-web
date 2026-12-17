# Average Delivery Time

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

- Only **completed delivery** orders (`channel = 'delivery'`, `delivered_at` not NULL) count.
- Delivery time of an order = `delivered_at - ordered_at` in **minutes**, including the hours and the seconds (1 h 05 min 30 s = 65.5 minutes).
- Per store: `deliveries` (count), `avg_minutes` (average, rounded to 1 decimal), `max_minutes` (longest, rounded to 1 decimal).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `store` | store name |
| 2 | `deliveries` | completed deliveries |
| 3 | `avg_minutes` | average minutes, 1 decimal |
| 4 | `max_minutes` | longest delivery in minutes, 1 decimal |

**Sorting:** By `store` ascending.

## Example output on the sample data (2/2 rows)

| store | deliveries | avg_minutes | max_minutes |
|---|---|---|---|
| Brightwater Mall | 2 | 44.3 | 58.6 |
| Harbor Point | 3 | 77.1 | 100.5 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
