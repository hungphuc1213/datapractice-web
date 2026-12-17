# Gross Amount: a Calculated Column

> Course: **Power BI Fundamentals** · Topic: **DAX Basics** · Difficulty: **easy** · Type: **DAX**

## Context

Sales wants to see how much the discounts cost: first, the amount of each order before discount.

## Requirements

- Add the calculated column `fact_orders[gross_amount] = fact_orders[quantity] * fact_orders[unit_price]`.
- Define `Gross Amount = SUM ( fact_orders[gross_amount] )`; the visual shows it by year.

## The graded visual

| | |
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

