# Same Period Last Year

> Course: **Power BI Fundamentals** · Topic: **DAX Basics** · Difficulty: **medium** · Type: **DAX**

## Context

To judge each month of 2025, the team compares it with the same month of 2024.

## Requirements

- Define `Total Revenue`, `Revenue`.
- Define `Revenue LY = CALCULATE ( [Revenue], SAMEPERIODLASTYEAR ( dim_date[date] ) )`.
- The visual: months of 2025 with `Revenue` and `Revenue LY`.

## The graded visual

| | |
|---|---|
| Rows | `dim_date[month]` |
| Values (measures to define) | `Revenue`, `Revenue LY` |
| Slicers / filters | `dim_date[year]` = 2025 |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

