# Sales by Region

> Course: **Power BI Fundamentals** · Topic: **Data Modeling Basics** · Difficulty: **easy** · Type: **DAX**

## Context

UrbanCart's model is a star schema: `fact_orders` in the middle, `dim_customer`, `dim_product`, `dim_channel` and `dim_date` around it, linked one-to-many. The South sales director wants total sales by region.

## Requirements

- Define `Total Revenue = SUM ( fact_orders[sales_amount] )` (all statuses).
- The visual groups it by `dim_customer[region]`: the filter reaches `fact_orders` through the relationship.

## The graded visual

| | |
|---|---|
| Rows | `dim_customer[region]` |
| Values (measures to define) | `Total Revenue` |
| Slicers / filters | none |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

