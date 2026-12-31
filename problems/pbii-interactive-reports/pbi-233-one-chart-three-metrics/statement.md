# One Chart, Three Metrics

> Course: **Intermediate Power BI** · Topic: **Interactive Reports** · Difficulty: **medium** · Type: **DAX**

## Context

Three almost identical charts fill the page. Replace them with one: the reader picks the metric from `metric_list`, a small table that is not connected to the model. For grading, the metric names are on the rows instead of in a slicer.

## Requirements

- `Revenue`: `sales_amount` of **Completed** orders.
- `Orders`: number of Completed orders. `Average Order Value`: `Revenue` / `Orders`.
- `Selected Metric`: the value of the metric on the row. When no single metric is chosen, as in the Total row, show `Revenue`.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `metric_list[metric_name]` (with the Total row) |
| Values (measures to define) | `Selected Metric` |
| Slicers / filters | `dim_date[year]` = 2025 |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`
- `metric_list`: no relationship

