# Build a Customer Profile Table

> Course: **Intermediate Power BI** · Topic: **Advanced Power Query** · Difficulty: **easy** · Type: **Power Query**

## Context

The CRM team wants one row per customer with four facts: how many orders, the first and the last order date, and the money spent. Cancelled and returned orders do not count.

## Requirements

- Start from `fact_orders` and keep the `Completed` orders.
- **Group By** `customer_id` with four aggregations: `orders` (Count Rows), `first_order` (Min of `order_date`), `last_order` (Max of `order_date`), `revenue` (Sum of `sales_amount`).

## Output

The table the last step returns, with the columns `customer_id`, `orders`, `first_order`, `last_order`, `revenue`, in this order (row order does not matter). Source tables: `fact_orders` (see the *Data* tab).

