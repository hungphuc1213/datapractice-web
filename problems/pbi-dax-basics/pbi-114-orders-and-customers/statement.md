# Measure Order Volume and Active Buyers

> Course: **Power BI Fundamentals** · Topic: **DAX & Evaluation Context** · Difficulty: **easy** · Type: **DAX**

## Context

The CEO wants to know whether growth comes from more buyers or from more orders per buyer. That takes two base measures.

![The finished visual in Power BI Desktop. Run your code: Test 1 gives the same numbers.](/pbi/visual-114.webp)

## Requirements

- `Total Orders`: number of rows of `fact_orders`.
- `Customers`: number of **distinct** customers who placed at least one order.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_date[year]` |
| Values (measures to define) | `Total Orders`, `Customers` |
| Slicers / filters | none |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

