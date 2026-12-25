# Benchmark Basket Size by Category

> Course: **Power BI Fundamentals** · Topic: **DAX & Evaluation Context** · Difficulty: **easy** · Type: **DAX**

## Context

Logistics is redesigning its standard box and needs the average basket size, in items per order, for each product category.

![The finished visual in Power BI Desktop. Run your code: Test 1 gives the same numbers.](/pbi/visual-115.webp)

## Requirements

- `Avg Quantity`: average of `quantity` per order.

## The graded visual

| Element | Setting |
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

