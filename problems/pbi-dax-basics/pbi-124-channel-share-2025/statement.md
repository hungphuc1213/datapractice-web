# Channel Share in 2025

> Course: **Power BI Fundamentals** · Topic: **DAX Basics** · Difficulty: **medium** · Type: **DAX**

## Context

UrbanCart pays a commission on Marketplace sales. Finance wants each channel's share of the 2025 completed revenue.

## Requirements

- Define `Total Revenue`, `Revenue`.
- Define `Channel %` with the same pattern as the region share, on `dim_channel`.

## The graded visual

| | |
|---|---|
| Rows | `dim_channel[channel_name]` |
| Values (measures to define) | `Channel %` |
| Slicers / filters | `dim_date[year]` = 2025 |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

