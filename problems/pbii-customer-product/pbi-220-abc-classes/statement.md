# ABC Classes for the Warehouse

> Course: **Intermediate Power BI** · Topic: **Customer and Product Analysis** · Difficulty: **hard** · Type: **DAX**

## Context

The warehouse can count some products every week and the rest once a quarter. It uses the ABC method: sort the products by revenue, add them up from the top, and split at 80% and 95%.

## Requirements

- `Revenue`: `sales_amount` of **Completed** orders.
- `Cumulative %`: `Revenue` of this product and of every product that sells more, divided by the `Revenue` of all products.
- `Class`: `A` up to and including 0.80, `B` up to and including 0.95, `C` above.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_product[product_name]` |
| Values (measures to define) | `Revenue`, `Cumulative %`, `Class` |
| Slicers / filters | `dim_date[year]` = 2025 |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

