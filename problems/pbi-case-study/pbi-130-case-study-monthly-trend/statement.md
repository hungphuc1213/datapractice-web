# Case Study 2: Monthly Trend

> Course: **Power BI Fundamentals** · Topic: **Share & Case Study** · Difficulty: **medium** · Type: **DAX**

## Context

The middle of the Sales Overview page is a line chart of the 2025 monthly Revenue, last year's line and the growth in the tooltip.

## Requirements

- Define `Revenue`, `Revenue LY` and `Revenue YoY %` (Completed orders).
- The visual: months of 2025.

## The graded visual

| | |
|---|---|
| Rows | `dim_date[month]` |
| Values (measures to define) | `Revenue`, `Revenue LY`, `Revenue YoY %` |
| Slicers / filters | `dim_date[year]` = 2025 |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

