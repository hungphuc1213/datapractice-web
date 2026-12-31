# Whom Should We Call First?

> Course: **Intermediate Power BI** · Topic: **Customer and Product Analysis** · Difficulty: **hard** · Type: **DAX**

## Context

The call centre can phone about 150 customers this month. The best list is not the biggest spenders but the good customers who have gone quiet. Group the customers by how **often** and how **recently** they bought, as of 30 June 2026.

## Requirements

- Create the calculated column `dim_customer[customer_group]`. Only **Completed** orders count.
- `No order`: never bought. `Loyal`: at least 5 orders, the last one at most 120 days before 30 June 2026. `At risk`: at least 5 orders, the last one longer ago. `Occasional`: everyone else.
- `Customers`: number of customers.
- `Revenue`: `sales_amount` of **Completed** orders.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_customer[customer_group]` |
| Values (measures to define) | `Customers`, `Revenue` |
| Slicers / filters | none |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

