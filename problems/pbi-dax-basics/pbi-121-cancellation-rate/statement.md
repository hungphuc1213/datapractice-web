# Cancellation Rate

> Course: **Power BI Fundamentals** · Topic: **DAX Basics** · Difficulty: **medium** · Type: **DAX**

## Context

Operations tracks the share of orders that end up cancelled, by channel.

## Requirements

- Define `Total Orders` and `Cancelled Orders = CALCULATE ( [Total Orders], fact_orders[status] = "Cancelled" )`.
- Define `Cancellation Rate = DIVIDE ( [Cancelled Orders], [Total Orders] )`.

## The graded visual

| | |
|---|---|
| Rows | `dim_channel[channel_name]` |
| Values (measures to define) | `Cancellation Rate` |
| Slicers / filters | none |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

