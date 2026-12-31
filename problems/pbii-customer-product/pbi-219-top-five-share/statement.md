# How Much Do the Top Five Bring In?

> Course: **Intermediate Power BI** · Topic: **Customer and Product Analysis** · Difficulty: **medium** · Type: **DAX**

## Context

If a region lives on five products, one empty shelf hurts. Management wants to see, for each region, how much of the revenue comes from **that region's own** five best products.

## Requirements

- `Revenue`: `sales_amount` of **Completed** orders.
- `Top 5 Revenue`: `Revenue` of the five products with the highest `Revenue` in the region of the row.
- `Top 5 Share %`: `Top 5 Revenue` divided by `Revenue`.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_customer[region]` |
| Values (measures to define) | `Revenue`, `Top 5 Revenue`, `Top 5 Share %` |
| Slicers / filters | `dim_date[year]` = 2025 |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

