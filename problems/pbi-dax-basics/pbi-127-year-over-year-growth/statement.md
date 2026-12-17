# Year-over-Year Growth

> Course: **Power BI Fundamentals** · Topic: **DAX Basics** · Difficulty: **medium** · Type: **DAX**

## Context

The annual report opens with one number: how much did the completed revenue grow compared with last year?

## Requirements

- Define `Total Revenue`, `Revenue`, `Revenue LY`.
- Define `Revenue YoY % = DIVIDE ( [Revenue] - [Revenue LY], [Revenue LY] )`; the visual shows it by year.

## The graded visual

| | |
|---|---|
| Rows | `dim_date[year]` |
| Values (measures to define) | `Revenue YoY %` |
| Slicers / filters | none |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

