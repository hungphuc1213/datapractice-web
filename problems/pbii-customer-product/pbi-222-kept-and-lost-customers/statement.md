# Kept and Lost Customers

> Course: **Intermediate Power BI** · Topic: **Customer and Product Analysis** · Difficulty: **medium** · Type: **DAX**

## Context

Revenue in 2025 grew a little, so nobody asked about customers. The regional managers now want to know how many buyers of 2024 came back in 2025, and how many did not.

## Requirements

- Only **Completed** orders count.
- `Kept Customers`: customers who bought in 2025 **and** in 2024.
- `Lost Customers`: customers who bought in 2024 but **not** in 2025.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_customer[region]` |
| Values (measures to define) | `Kept Customers`, `Lost Customers` |
| Slicers / filters | `dim_date[year]` = 2025 |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

