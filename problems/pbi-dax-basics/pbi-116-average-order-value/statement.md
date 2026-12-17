# Average Order Value

> Course: **Power BI Fundamentals** · Topic: **DAX Basics** · Difficulty: **easy** · Type: **DAX**

## Context

AOV (average order value) is revenue divided by the number of orders. Marketing follows it by year.

## Requirements

- Define `Total Revenue` and `Total Orders` (see the previous problems).
- Define `AOV = DIVIDE ( [Total Revenue], [Total Orders] )`.

## The graded visual

| | |
|---|---|
| Rows | `dim_date[year]` |
| Values (measures to define) | `AOV` |
| Slicers / filters | none |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

