# Check the Access List before Publishing

> Course: **Intermediate Power BI** · Topic: **Performance and Security** · Difficulty: **medium** · Type: **DAX**

## Context

Next week the report gets row-level security: each manager will only see the regions listed for them in `user_access`. A mistake in this list shows one manager the figures of another. Build the check table that IT and Sales will sign off.

## Requirements

- `Revenue`: `sales_amount` of **Completed** orders.
- `Visible Revenue`: `Revenue` of all regions listed for the person on the row. One person can have **several** regions.
- `Visible Share %`: `Visible Revenue` divided by the `Revenue` of the whole company.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `user_access[email]` |
| Values (measures to define) | `Visible Revenue`, `Visible Share %` |
| Slicers / filters | `dim_date[year]` = 2025 |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`
- `user_access`: no relationship

