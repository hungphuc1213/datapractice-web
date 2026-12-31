# Yesterday's Orders, Yesterday's Cost

> Course: **Intermediate Power BI** · Topic: **Advanced Data Modeling** · Difficulty: **hard** · Type: **DAX**

## Context

Suppliers raised their prices several times. `fact_orders[cost_amount]` was computed with today's cost, so the margin of old orders looks worse than it was. `cost_history` keeps each cost with its period: `valid_from` and `valid_to`, both included.

## Requirements

- `Revenue`: `sales_amount` of **Completed** orders.
- `Margin % (Current Cost)`: (`Revenue` − `cost_amount` of Completed orders) / `Revenue`.
- `Margin % (Cost at Order)`: the same margin, where each order uses `quantity` × the `unit_cost` valid on its `order_date`. A calculated column on `fact_orders` is a good place to look that cost up.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_product[category]` |
| Values (measures to define) | `Margin % (Current Cost)`, `Margin % (Cost at Order)` |
| Slicers / filters | none |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`
- `cost_history`: no relationship

