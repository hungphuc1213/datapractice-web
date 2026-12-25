# Compute Average Order Value (AOV)

> Course: **Power BI Fundamentals** · Topic: **DAX & Evaluation Context** · Difficulty: **easy** · Type: **DAX**

## Context

Order volume is rising, but marketing suspects each order is worth less. Average order value settles the question.

![The finished visual in Power BI Desktop. Run your code: Test 1 gives the same numbers.](/pbi/visual-116.webp)

## Requirements

- `Total Revenue`: sum of `sales_amount`, every order status.
- `Total Orders`: number of rows of `fact_orders`.
- `AOV`: revenue per order, built from the two measures above with a safe division.

## The graded visual

| Element | Setting |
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

