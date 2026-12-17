# Gross Margin %

> Course: **Power BI Fundamentals** · Topic: **DAX Basics** · Difficulty: **medium** · Type: **DAX**

## Context

`cost_amount` holds the purchase cost of each order. Finance wants the gross margin as a share of revenue, by category.

## Requirements

- Define `Total Revenue` and `Total Cost = SUM ( fact_orders[cost_amount] )`.
- Define `Margin % = DIVIDE ( [Total Revenue] - [Total Cost], [Total Revenue] )` (a fraction: 0.28 = 28%).

## The graded visual

| | |
|---|---|
| Rows | `dim_product[category]` |
| Values (measures to define) | `Margin %` |
| Slicers / filters | none |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

