# Average Items per Order

> Course: **Power BI Fundamentals** · Topic: **DAX Basics** · Difficulty: **easy** · Type: **DAX**

## Context

Logistics sizes its standard box on the average number of items per order, by product category.

## Requirements

- Define `Avg Quantity = AVERAGE ( fact_orders[quantity] )`.
- The visual shows it by `dim_product[category]`.

## The graded visual

| | |
|---|---|
| Rows | `dim_product[category]` |
| Values (measures to define) | `Avg Quantity` |
| Slicers / filters | none |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

