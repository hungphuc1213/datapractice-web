# Customers above the Average

> Course: **Intermediate Power BI** · Topic: **Iterators & Context Transition** · Difficulty: **hard** · Type: **DAX**

## Context

The loyalty programme starts with the customers who spend more than the average customer **of their region**. Before sending invitations, Marketing needs to know how many there are.

## Requirements

- `Revenue`: `sales_amount` of **Completed** orders.
- `Avg Revenue per Customer`: average `Revenue` of the customers who have revenue in 2025.
- `Customers above Avg`: number of customers whose `Revenue` is higher than that average, within the region of the row.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_customer[region]` |
| Values (measures to define) | `Avg Revenue per Customer`, `Customers above Avg` |
| Slicers / filters | `dim_date[year]` = 2025 |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

