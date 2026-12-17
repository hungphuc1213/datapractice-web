# Revenue by Category

> Course: **SQL Fundamentals** · Topic: **Case Study: Sales Report** · Difficulty: **easy** · Dialect: **PostgreSQL**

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

- Only lines of **completed** orders count.
- Line revenue = quantity × unit_price × (100 − discount_pct) / 100.
- Per category: `units` (sum of quantity), `revenue` (sum of line revenue, rounded to 0 decimals).
- Categories without completed sales do not appear.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `category` | product category |
| 2 | `units` | units sold |
| 3 | `revenue` | net revenue, 0 decimals |

**Sorting:** By `revenue` descending, then `category` ascending.

## Example output on the sample data (3/3 rows)

| category | units | revenue |
|---|---|---|
| Pantry | 43 | 3668450 |
| Dairy | 33 | 1742100 |
| Produce | 21 | 695000 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
