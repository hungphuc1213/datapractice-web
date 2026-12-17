# Case Study 3: Revenue by City

> Course: **Power BI Fundamentals** · Topic: **Share & Case Study** · Difficulty: **medium** · Type: **DAX**

## Context

The bottom of the page breaks the 2025 Revenue down by city, with each city's share.

## Requirements

- Define `Revenue` (Completed).
- Define `City % = DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_customer[city] ) ) )`.

## The graded visual

| | |
|---|---|
| Rows | `dim_customer[city]` |
| Values (measures to define) | `Revenue`, `City %` |
| Slicers / filters | `dim_date[year]` = 2025 |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

