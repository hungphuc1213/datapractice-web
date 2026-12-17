# Single-Channel Customers

> Course: **Intermediate SQL** · Topic: **Set Operations & Advanced GROUP BY** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at TechZone, a fictional electronics retailer. Every sale, online or in a store, is a row of `sales`; a returned sale keeps its row with `returned = true`. Marketing targets customers who use only one channel, with a different message per channel.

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

- All sales count (returned ones too).
- Return the customers who bought **only online** with `only_channel = 'online'` and those who bought **only in stores** with `only_channel = 'store'`. Customers who used both channels do not appear.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `customer_id` | customer id |
| 2 | `only_channel` | 'online' or 'store' |

**Sorting:** By `customer_id` ascending.

## Example output on the sample data (3/3 rows)

| customer_id | only_channel |
|---|---|
| 1 | online |
| 4 | store |
| 7 | online |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
