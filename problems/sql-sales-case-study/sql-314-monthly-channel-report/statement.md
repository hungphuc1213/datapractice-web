# Monthly Channel Report

> Course: **SQL Fundamentals** · Topic: **Case Study: Sales Report** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at GreenMart, a fictional grocery chain. The quarterly sales report is built from four tables: customers, products, orders and the lines of each order.

## Data

**`customers`**

| Column | Type | Description |
|---|---|---|
| `customer_id` | INTEGER | customer id |
| `full_name` | TEXT | customer name (two customers can share a name) |
| `city` | TEXT | city |
| `segment` | TEXT | 'Consumer' or 'Business' |

**`products`**

| Column | Type | Description |
|---|---|---|
| `product_id` | INTEGER | product id |
| `product_name` | TEXT | product name |
| `category` | TEXT | product category |
| `unit_price` | INTEGER | list price per unit (VND) |

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | INTEGER | order id |
| `customer_id` | INTEGER | customer who placed the order |
| `order_date` | DATE | order date |
| `channel` | TEXT | 'store' or 'online' |
| `status` | TEXT | 'completed' or 'cancelled' |

**`order_items`**

| Column | Type | Description |
|---|---|---|
| `order_id` | INTEGER | order |
| `product_id` | INTEGER | product |
| `quantity` | INTEGER | units bought |
| `discount_pct` | INTEGER | discount on this line in % (0-30) |

## Requirements

- Only **completed** orders.
- Per month (`month_start` = first day of the month of `order_date`, DATE) and `channel`: `orders` (completed orders), `revenue` (net line revenue, rounded to 0), `aov` = revenue / orders (average **order** value, not average line), rounded to 0.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `month_start` | first day of the month |
| 2 | `channel` | store / online |
| 3 | `orders` | completed orders |
| 4 | `revenue` | net revenue, 0 decimals |
| 5 | `aov` | revenue per order, 0 decimals |

**Sorting:** By `month_start`, then `channel` ascending.

## Example output on the sample data (6/6 rows)

| month_start | channel | orders | revenue | aov |
|---|---|---|---|---|
| 2026-01-01 | online | 2 | 1174100 | 587050 |
| 2026-01-01 | store | 3 | 2163700 | 721233 |
| 2026-02-01 | online | 1 | 559000 | 559000 |
| 2026-02-01 | store | 1 | 514600 | 514600 |
| 2026-03-01 | online | 1 | 384750 | 384750 |
| 2026-03-01 | store | 6 | 1309400 | 218233 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
