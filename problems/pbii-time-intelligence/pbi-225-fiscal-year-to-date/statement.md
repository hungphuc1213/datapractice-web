# A Year That Starts in July

> Course: **Intermediate Power BI** · Topic: **Advanced Time Intelligence** · Difficulty: **easy** · Type: **DAX**

## Context

UrbanCart's parent company closes its books on 30 June. Its controllers cannot use a running total that restarts in January.

## Requirements

- `Revenue`: `sales_amount` of **Completed** orders.
- `Revenue FYTD`: running total of `Revenue` since the start of the fiscal year, which runs from 1 July to 30 June.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_date[month]` |
| Values (measures to define) | `Revenue`, `Revenue FYTD` |
| Slicers / filters | `dim_date[year]` = 2025 |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

