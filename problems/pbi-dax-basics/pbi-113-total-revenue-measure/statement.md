# Your First Measure: Total Revenue

> Course: **Power BI Fundamentals** · Topic: **DAX Basics** · Difficulty: **easy** · Type: **DAX**

## Context

Every report of the course reuses one base measure: the sum of `sales_amount`.

## Requirements

- Define `Total Revenue = SUM ( fact_orders[sales_amount] )`.
- The visual shows it by sales channel (`dim_channel[channel_name]`).

## The graded visual

| | |
|---|---|
| Rows | `dim_channel[channel_name]` |
| Values (measures to define) | `Total Revenue` |
| Slicers / filters | none |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

