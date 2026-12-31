# New Customers Each Month

> Course: **Intermediate Power BI** · Topic: **Customer and Product Analysis** · Difficulty: **hard** · Type: **DAX**

## Context

Marketing pays for ads to win **new** customers. The number of buyers per month does not tell them whether the ads work, because regular customers are in it too.

## Requirements

- `Revenue`: `sales_amount` of **Completed** orders.
- `Buyers`: number of different customers with a Completed order in the month.
- `New Customers`: buyers of the month who have **no Completed order before** the month, in any earlier year either.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_date[month]` |
| Values (measures to define) | `Buyers`, `New Customers` |
| Slicers / filters | `dim_date[year]` = 2025 |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

