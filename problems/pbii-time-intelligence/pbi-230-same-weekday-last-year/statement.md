# Sunday against Sunday

> Course: **Intermediate Power BI** · Topic: **Advanced Time Intelligence** · Difficulty: **medium** · Type: **DAX**

## Context

The store managers compare daily revenue with last year. 7 June 2026 is a Sunday, 7 June 2025 was a Saturday, so the comparison is off by one weekday. Retailers go back 364 days instead: exactly 52 weeks.

## Requirements

- `Revenue`: `sales_amount` of **Completed** orders.
- `Revenue 52W Ago`: `Revenue` of the day exactly 364 days earlier.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_date[date]` |
| Values (measures to define) | `Revenue`, `Revenue 52W Ago` |
| Slicers / filters | `dim_date[year]` = 2026, `dim_date[month]` = 6 |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

