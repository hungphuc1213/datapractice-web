# Region Share in 2025

> Course: **Power BI Fundamentals** · Topic: **DAX Basics** · Difficulty: **medium** · Type: **DAX**

## Context

With the year slicer on 2025, what share of the completed revenue comes from each region? The year must stay in the denominator.

## Requirements

- Define `Total Revenue`, `Revenue`.
- Define `Region % = DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_customer[region] ) ) )`.

## The graded visual

| | |
|---|---|
| Rows | `dim_customer[region]` |
| Values (measures to define) | `Region %` |
| Slicers / filters | `dim_date[year]` = 2025 |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

