# Repair: The Measure That Takes Too Long

> Course: **Intermediate Power BI** · Topic: **Performance and Security** · Difficulty: **hard** · Type: **DAX**

## Context

Fraud control reviews every order that is more than twice as large as the customer's own average. The measure in the editor gives the right number, but it calculates that average again for **every order**, and it cannot be used as a slicer. Move the work into columns that are calculated once, during the refresh.

## Requirements

- Create `dim_customer[average_order]`: average `sales_amount` of the customer's Completed orders, over all years.
- Create `fact_orders[order_size]`: `Large` when `sales_amount` is **above 2 ×** the average of its customer, otherwise `Normal`.
- `Orders`: number of Completed orders.
- `Revenue`: `sales_amount` of **Completed** orders.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `fact_orders[order_size]` |
| Values (measures to define) | `Orders`, `Revenue` |
| Slicers / filters | none |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

