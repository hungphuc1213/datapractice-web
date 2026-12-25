# Quantify Gross Sales Before Discount

> Course: **Power BI Fundamentals** · Topic: **DAX & Evaluation Context** · Difficulty: **easy** · Type: **DAX**

## Context

Sales wants to know what promotions really cost. The first step is gross sales: the value of each order at its unit price, before any discount.

![The finished visual in Power BI Desktop. Run your code: Test 1 gives the same numbers.](/pbi/visual-112.webp)

## Requirements

- Calculated column `fact_orders[gross_amount]`: quantity times unit price, for each order.
- `Gross Amount`: sum of that column.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_date[year]` |
| Values (measures to define) | `Gross Amount` |
| Slicers / filters | none |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

