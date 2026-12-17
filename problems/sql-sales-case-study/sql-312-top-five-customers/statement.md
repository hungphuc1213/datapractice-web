# Top Five Customers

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

- Revenue as in the category report: lines of **completed** orders, quantity × unit_price × (100 − discount_pct) / 100.
- Per **customer** (two customers can have the same name: group by `customer_id`): `orders` = number of completed orders, `revenue` rounded to 0 decimals.
- Return the 5 customers with the highest revenue; if revenues are equal, the smaller `customer_id` comes first.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `customer_id` | customer id |
| 2 | `full_name` | customer name |
| 3 | `orders` | completed orders (distinct) |
| 4 | `revenue` | net revenue, 0 decimals |

**Sorting:** By `revenue` descending, then `customer_id` ascending.

## Example output on the sample data (5/5 rows)

| customer_id | full_name | orders | revenue |
|---|---|---|---|
| 5 | Le Chi | 5 | 2299600 |
| 8 | Dang Khanh | 2 | 1302000 |
| 9 | Tran Binh | 1 | 688200 |
| 7 | Do Minh | 1 | 514600 |
| 10 | Tran Binh | 2 | 483950 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
