# Orders by Day Part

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
- `day_part` from the hour of `ordered_at`: hours 6-10 → `'Morning'`, 11-13 → `'Lunch'`, 14-17 → `'Afternoon'`, 18-21 → `'Evening'`, any other hour → `'Late'`. Example: 13:59:59 is hour 13 → `'Lunch'`; 14:00:00 → `'Afternoon'`.
- `orders`: completed orders; `revenue`: sum of `amount`.
- Only day parts with at least one completed order appear.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `day_part` | Morning / Lunch / Afternoon / Evening / Late |
| 2 | `orders` | completed orders |
| 3 | `revenue` | sum of amount |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (5/5 rows)

| day_part | orders | revenue |
|---|---|---|
| Afternoon | 5 | 430000 |
| Evening | 7 | 505000 |
| Late | 1 | 90000 |
| Lunch | 5 | 545000 |
| Morning | 4 | 175000 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
