# Rank the Products

> Course: **Intermediate Power BI** · Topic: **Customer and Product Analysis** · Difficulty: **easy** · Type: **DAX**

## Context

The buying team meets the suppliers next week and wants a ranking of all 60 products by 2025 revenue. In the first draft every product was number 1.

## Requirements

- `Revenue`: `sales_amount` of **Completed** orders.
- `Product Rank`: position of the product among **all** products, 1 for the highest `Revenue`.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_product[product_name]` |
| Values (measures to define) | `Revenue`, `Product Rank` |
| Slicers / filters | `dim_date[year]` = 2025 |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

