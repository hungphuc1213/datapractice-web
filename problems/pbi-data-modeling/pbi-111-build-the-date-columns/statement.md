# Build the Date Columns

> Course: **Power BI Fundamentals** · Topic: **Data Modeling Basics** · Difficulty: **medium** · Type: **DAX**

## Context

In this problem `dim_date` only has its `date` column (one row per day of 2024-2025, marked as date table). Finance reports by year and quarter, so the date table needs those columns.

## Requirements

- Add the calculated column `dim_date[year] = YEAR ( dim_date[date] )`.
- Add `dim_date[quarter]` holding `Q1` ... `Q4` (`"Q" & QUARTER ( dim_date[date] )`).
- Define `Total Revenue` (all statuses): the visual shows it by year and quarter.

## The graded visual

| | |
|---|---|
| Rows | `dim_date[year]`, `dim_date[quarter]` |
| Values (measures to define) | `Total Revenue` |
| Slicers / filters | none |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

In this problem `dim_date` only has its `date` column.

