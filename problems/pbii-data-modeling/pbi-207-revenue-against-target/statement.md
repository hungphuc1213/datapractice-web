# Revenue against Target

> Course: **Intermediate Power BI** · Topic: **Advanced Data Modeling** · Difficulty: **easy** · Type: **DAX**

## Context

Finance asks one question every month: are we on target? Revenue comes from `fact_orders` (one row per order) and the target from `fact_target` (one row per month and region). The two facts meet in `dim_date`.

## Requirements

- `Revenue`: `sales_amount` of **Completed** orders.
- `Target`: sum of `target_amount`.
- `Achievement %`: `Revenue` divided by `Target`, as a fraction.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_date[month]` |
| Values (measures to define) | `Revenue`, `Target`, `Achievement %` |
| Slicers / filters | `dim_date[year]` = 2026 |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`
- `fact_target.month_start` → `dim_date.date`

