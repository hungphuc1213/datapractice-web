# Customers Without a Purchase

> Course: **SQL Fundamentals** · Topic: **Case Study: Sales Report** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at GreenMart, a fictional grocery chain. The quarterly sales report is built from four tables: customers, products, orders and the lines of each order. Marketing wants to win back the customers who have not completed any order this quarter.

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

- List the customers with **no completed order** (no order at all, or only cancelled orders).
- `cancelled_orders`: number of cancelled orders of that customer (0 when none).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `customer_id` | customer id |
| 2 | `full_name` | customer name |
| 3 | `city` | city |
| 4 | `cancelled_orders` | number of cancelled orders |

**Sorting:** By `customer_id` ascending.

## Example output on the sample data (4/4 rows)

| customer_id | full_name | city | cancelled_orders |
|---|---|---|---|
| 1 | Vo Ha | Can Tho | 0 |
| 2 | Do Minh | Ho Chi Minh City | 0 |
| 11 | Le Chi | Quy Nhon | 1 |
| 12 | Hoang Giang | Quy Nhon | 0 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
