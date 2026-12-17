# Completed Revenue with CALCULATE

> Course: **Power BI Fundamentals** · Topic: **DAX Basics** · Difficulty: **easy** · Type: **DAX**

## Context

Cancelled and returned orders bring no money. From now on, the course's main KPI is the revenue of **Completed** orders.

## Requirements

- Define `Total Revenue`.
- Define `Revenue = CALCULATE ( [Total Revenue], fact_orders[status] = "Completed" )`; the visual shows both by year.

## The graded visual

| | |
|---|---|
| Rows | `dim_date[year]` |
| Values (measures to define) | `Total Revenue`, `Revenue` |
| Slicers / filters | none |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

