# Basket Size by City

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

- Only **completed** orders. The city is the customer's city.
- Per city: `orders` (completed orders), `avg_units` = total units / orders, `avg_lines` = number of order lines / orders, both rounded to 2 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `city` | customer city |
| 2 | `orders` | completed orders |
| 3 | `avg_units` | units per order, 2 decimals |
| 4 | `avg_lines` | lines per order, 2 decimals |

**Sorting:** By `city` ascending.

## Example output on the sample data (4/4 rows)

| city | orders | avg_units | avg_lines |
|---|---|---|---|
| Can Tho | 2 | 8.5 | 3.5 |
| Da Nang | 4 | 4.25 | 2 |
| Ha Noi | 2 | 12.5 | 3.5 |
| Ho Chi Minh City | 6 | 6.33 | 2.17 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
