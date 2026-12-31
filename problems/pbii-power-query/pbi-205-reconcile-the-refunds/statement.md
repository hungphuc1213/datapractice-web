# Reconcile Refunds with Orders

> Course: **Intermediate Power BI** · Topic: **Advanced Power Query** · Difficulty: **hard** · Type: **Power Query**

## Context

The bank splits large refunds into two payments, so an order can appear twice in `refunds`. The auditor asks for one row per refunded order: what was sold, what was paid back, and the share it represents.

## Requirements

- Start from `refunds` and **Group By** `order_id`: `payments` (Count Rows) and `refunded` (Sum of `refund_amount`).
- **Merge** with `fact_orders` on `order_id` (Left Outer) and expand `sales_amount`.
- **Custom Column** `refund_rate` = `[refunded] / [sales_amount]`.
- Keep `order_id`, `payments`, `sales_amount`, `refunded`, `refund_rate`.

## Output

The table the last step returns, with the columns `order_id`, `payments`, `sales_amount`, `refunded`, `refund_rate`, in this order (row order does not matter). Source tables: `refunds`, `fact_orders` (see the *Data* tab).

