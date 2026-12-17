# City Sales Summary

> Course: **SQL Fundamentals** · Topic: **Case Study: Sales Report** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at GreenMart, a fictional grocery chain. The quarterly sales report is built from four tables: customers, products, orders and the lines of each order. The report ends with one summary row per city.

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

- One row for **every** city that has customers, including cities where nobody completed an order.
- `customers`: customers living in the city; `buyers`: those with at least one completed order.
- `buyer_rate` = buyers / customers × 100, rounded to 1 decimal.
- `revenue`: net revenue of the completed orders of the city's customers, rounded to 0; **0** for a city without buyers.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `city` | city |
| 2 | `customers` | customers in the city |
| 3 | `buyers` | customers with a completed order |
| 4 | `buyer_rate` | buyers per 100 customers, 1 decimal |
| 5 | `revenue` | net revenue, 0 decimals |

**Sorting:** By `revenue` descending, then `city` ascending.

## Example output on the sample data (5/5 rows)

| city | customers | buyers | buyer_rate | revenue |
|---|---|---|---|---|
| Ha Noi | 2 | 2 | 100 | 2685200 |
| Ho Chi Minh City | 2 | 1 | 50 | 1625000 |
| Da Nang | 4 | 4 | 100 | 1516450 |
| Can Tho | 2 | 1 | 50 | 25000 |
| Quy Nhon | 2 | 0 | 0 | 0 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
