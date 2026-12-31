# A Headline That Writes Itself

> Course: **Intermediate Power BI** · Topic: **Interactive Reports** · Difficulty: **medium** · Type: **DAX**

## Context

Managers read the title and skip the chart. So the title should give the answer: "North: 97.3% of target". One region, *Unknown*, has revenue but no target, and nobody should be blamed for that.

## Requirements

- `Revenue`: `sales_amount` of **Completed** orders. `Target`: the target of the region on the row (`fact_target` has no relationship with the region). `Achievement %`: `Revenue` / `Target`.
- `Status`: `On target` from 100%, `Close` from 95%, `Behind` below that, `No target` when there is no target.
- `Headline`: `<region>: <achievement> of target`, with one decimal (format `0.0%`), or `<region>: no target`.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_customer[region]` |
| Values (measures to define) | `Achievement %`, `Status`, `Headline` |
| Slicers / filters | `dim_date[year]` = 2025, `dim_date[quarter]` = Q3 |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`
- `fact_target.month_start` → `dim_date.date`

