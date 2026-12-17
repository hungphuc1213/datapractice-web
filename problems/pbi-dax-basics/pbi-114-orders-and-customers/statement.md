# Count Orders and Customers

> Course: **Power BI Fundamentals** · Topic: **DAX Basics** · Difficulty: **easy** · Type: **DAX**

## Context

The CEO's first two questions: how many orders did we take, and how many different customers bought?

## Requirements

- Define `Total Orders = COUNTROWS ( fact_orders )`.
- Define `Customers = DISTINCTCOUNT ( fact_orders[customer_id] )`.
- The visual shows both by year.

## The graded visual

| | |
|---|---|
| Rows | `dim_date[year]` |
| Values (measures to define) | `Total Orders`, `Customers` |
| Slicers / filters | none |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

