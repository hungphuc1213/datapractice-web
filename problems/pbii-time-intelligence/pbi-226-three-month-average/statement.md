# Smooth the Line

> Course: **Intermediate Power BI** · Topic: **Advanced Time Intelligence** · Difficulty: **medium** · Type: **DAX**

## Context

Monthly revenue jumps up and down, and every meeting starts with a discussion of last month's peak. A three-month average shows where the line is really going. Months that have not happened yet must stay empty.

## Requirements

- `Revenue`: `sales_amount` of **Completed** orders.
- `Revenue 3M Avg`: average monthly `Revenue` of this month and the two before it: three **whole** months, across the turn of the year too. **Blank** when the month has no revenue.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_date[month]` |
| Values (measures to define) | `Revenue`, `Revenue 3M Avg` |
| Slicers / filters | `dim_date[year]` = 2026 |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

