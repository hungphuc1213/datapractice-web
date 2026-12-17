# Order Size with SWITCH

> Course: **Power BI Fundamentals** · Topic: **DAX Basics** · Difficulty: **medium** · Type: **DAX**

## Context

Sales classifies orders by amount: `Large` from 5,000,000 VND, `Medium` from 1,000,000 VND, `Small` below.

## Requirements

- Add the calculated column `fact_orders[order_size]` with `SWITCH ( TRUE (), ... )` on `sales_amount`.
- Define `Total Orders` and `Total Revenue`: the visual shows them by `fact_orders[order_size]`.

## The graded visual

| | |
|---|---|
| Rows | `fact_orders[order_size]` |
| Values (measures to define) | `Total Orders`, `Total Revenue` |
| Slicers / filters | none |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

