# Ordered or Shipped?

> Course: **Intermediate Power BI** · Topic: **Advanced Data Modeling** · Difficulty: **medium** · Type: **DAX**

## Context

Sales reports revenue on the order date, Logistics on the shipping date, and the two never agree at the end of a month. `fact_orders[ship_date]` has an **inactive** relationship with `dim_date`, so one page can show both.

## Requirements

- `Revenue`: `sales_amount` of **Completed** orders. It follows `order_date`.
- `Shipped Revenue`: the same revenue, by `ship_date`.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_date[month]` |
| Values (measures to define) | `Revenue`, `Shipped Revenue` |
| Slicers / filters | `dim_date[year]` = 2025 |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`
- `fact_orders.ship_date` → `dim_date.date` (**inactive**)

