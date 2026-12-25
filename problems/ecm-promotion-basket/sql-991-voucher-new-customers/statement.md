# Which Voucher Brings New Customers?

> Course: **E-commerce & Retail Analytics** · Topic: **Promotions & Market Basket** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Lumo Mart**, a (fictional) online marketplace. Three vouchers ran in May. The team says each one "acquired" hundreds of customers. Many of them had already bought before.

## Data

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | INTEGER | order (not in date order) |
| `customer_id` | INTEGER | customer |
| `order_date` | DATE | day; at most one order per customer and day |
| `voucher_code` | TEXT | voucher, NULL when none was used |
| `discount` | INTEGER | voucher cost (VND) |

## Requirements

- A customer is new on their **first order by date**, with or without a voucher.
- `new_customers` = orders with this voucher that are the customer's first order; `new_customer_pct` = share of the voucher's orders, 2 decimals.
- `cost_per_new_customer` = **all** the discount given with this voucher / `new_customers`, 0 decimals, NULL when there are none.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `voucher_code` | voucher |
| 2 | `orders` | orders with the voucher |
| 3 | `new_customers` | first orders |
| 4 | `new_customer_pct` | % new |
| 5 | `cost_per_new_customer` | VND per new customer |

**Sorting:** By `voucher_code` A→Z.

## Example output on the sample data (3/3 rows)

| voucher_code | orders | new_customers | new_customer_pct | cost_per_new_customer |
|---|---|---|---|---|
| HELLO50 | 16 | 4 | 25 | 200000 |
| MAY10 | 15 | 8 | 53.33 | 18750 |
| SHIP0 | 13 | 2 | 15.38 | 162500 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
