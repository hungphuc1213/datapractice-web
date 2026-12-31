# Repair: The Total That Restarts

> Course: **Intermediate Power BI** · Topic: **Advanced Time Intelligence** · Difficulty: **medium** · Type: **DAX**

## Context

The founders want one line that climbs from the first order in January 2024 until today. The formula in the editor runs without an error, but the line falls back every January. Repair it.

## Requirements

- `Revenue`: `sales_amount` of **Completed** orders.
- `Revenue to Date`: all `Revenue` from the first day of the data to the end of the quarter on the row. **Blank** for quarters without revenue.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_date[year]`, `dim_date[quarter]` |
| Values (measures to define) | `Revenue`, `Revenue to Date` |
| Slicers / filters | none |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

