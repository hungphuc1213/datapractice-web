# Bring the Target to the Region

> Course: **Intermediate Power BI** · Topic: **Advanced Data Modeling** · Difficulty: **medium** · Type: **DAX**

## Context

The regional managers want the same comparison by region. `fact_target` has a `region` column, but `dim_customer[region]` repeats for many customers, so no one-to-many relationship is possible between them.

## Requirements

- `Revenue`: `sales_amount` of **Completed** orders.
- `Target`: the target of the region on the row. Pass the region filter with `TREATAS`.
- `Achievement %`: `Revenue` divided by `Target`.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_customer[region]` |
| Values (measures to define) | `Revenue`, `Target`, `Achievement %` |
| Slicers / filters | `dim_date[year]` = 2025 |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`
- `fact_target.month_start` → `dim_date.date`

