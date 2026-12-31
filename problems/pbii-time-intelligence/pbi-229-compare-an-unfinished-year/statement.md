# Half a Year against a Full Year

> Course: **Intermediate Power BI** · Topic: **Advanced Time Intelligence** · Difficulty: **hard** · Type: **DAX**

## Context

The 2026 report shows a collapse in every channel. But the data ends in June 2026, and the report compares six months with twelve. Some channels may really be shrinking; right now nobody can tell which.

## Requirements

- `Revenue`: `sales_amount` of **Completed** orders.
- `Revenue LY to Date`: `Revenue` of 2025, but only up to the same day as the last order in the data (whatever its channel or status).
- `YoY %`: change of `Revenue` against `Revenue LY to Date`.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_channel[channel_name]` |
| Values (measures to define) | `Revenue`, `Revenue LY to Date`, `YoY %` |
| Slicers / filters | `dim_date[year]` = 2026 |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

