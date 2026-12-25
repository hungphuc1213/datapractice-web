# A Fair Return Rate

> Course: **E-commerce & Retail Analytics** · Topic: **Returns & Seller Quality** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Lumo Mart**, a (fictional) online marketplace. Customers may return a product within 30 days of delivery. Today is 30 June 2026. A colleague reports that returns "fell sharply in June". In fact, June customers have not finished their 30 days yet.

## Data

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | INTEGER | order |
| `category` | TEXT | category |
| `delivered_date` | DATE | delivery day, NULL if not delivered |

**`returns`**

| Column | Type | Description |
|---|---|---|
| `return_id` | INTEGER | return parcel |
| `order_id` | INTEGER | order; can appear twice (two parcels) |
| `return_date` | DATE | day of the return request |

## Requirements

- Keep only **mature** orders: delivered on or before **31 May 2026**, so that all 30 days have passed.
- `returned_orders` = orders with at least one return within 30 days of delivery (day 30 included). Count orders, not parcels.
- `return_rate_pct` = `returned_orders` / `delivered_orders` × 100, 2 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `category` | category |
| 2 | `delivered_orders` | mature delivered orders |
| 3 | `returned_orders` | orders returned in time |
| 4 | `return_rate_pct` | return rate |

**Sorting:** By `return_rate_pct` descending, then `category` A→Z.

## Example output on the sample data (3/3 rows)

| category | delivered_orders | returned_orders | return_rate_pct |
|---|---|---|---|
| Home | 14 | 5 | 35.71 |
| Fashion | 12 | 3 | 25 |
| Electronics | 13 | 3 | 23.08 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
