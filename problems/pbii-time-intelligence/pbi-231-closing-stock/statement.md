# Stock Does Not Add Up over Time

> Course: **Intermediate Power BI** · Topic: **Advanced Time Intelligence** · Difficulty: **medium** · Type: **DAX**

## Context

`fact_stock` holds one count per category, taken on the last working day of each month. A quarter contains three counts of the same goods. The report added them up and showed three times the real stock.

## Requirements

- `Closing Stock`: `stock_units` on the **last day that has a count** within the quarter.
- The Total row shows the latest count of the year. Counting stops in June 2026.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_date[quarter]` (with the Total row) |
| Values (measures to define) | `Closing Stock` |
| Slicers / filters | `dim_date[year]` = 2026 |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`
- `fact_stock.count_date` → `dim_date.date`

