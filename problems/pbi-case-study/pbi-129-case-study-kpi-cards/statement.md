# Case Study 1: KPI Cards for 2025

> Course: **Power BI Fundamentals** · Topic: **Share & Case Study** · Difficulty: **medium** · Type: **DAX**

## Context

UrbanCart's CEO asks for a one-page **Sales Overview 2025**. The top row shows four KPI cards on **Completed** orders: Revenue, Completed Orders, AOV and Margin %. The page filter is year = 2025.

## Requirements

- `Revenue` and `Completed Orders` count Completed orders only.
- `AOV (Completed) = DIVIDE ( [Revenue], [Completed Orders] )`.
- `Margin % (Completed)` = (Revenue − cost of the completed orders) / Revenue.

## The graded visual

| | |
|---|---|
| Rows | none (one total row) |
| Values (measures to define) | `Revenue`, `Completed Orders`, `AOV (Completed)`, `Margin % (Completed)` |
| Slicers / filters | `dim_date[year]` = 2025 |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

