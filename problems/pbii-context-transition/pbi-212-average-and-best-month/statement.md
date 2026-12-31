# An Average Month and the Best Month

> Course: **Intermediate Power BI** · Topic: **Iterators & Context Transition** · Difficulty: **easy** · Type: **DAX**

## Context

To plan stock, the category managers ask how much a normal month of 2025 brings in, and how much the best one did.

## Requirements

- `Revenue`: `sales_amount` of **Completed** orders.
- `Avg Monthly Revenue`: the average of the monthly `Revenue`.
- `Best Month Revenue`: the highest monthly `Revenue`.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_product[category]` |
| Values (measures to define) | `Avg Monthly Revenue`, `Best Month Revenue` |
| Slicers / filters | `dim_date[year]` = 2025 |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

