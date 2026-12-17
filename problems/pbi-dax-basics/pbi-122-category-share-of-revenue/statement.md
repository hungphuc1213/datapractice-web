# Category Share of Revenue

> Course: **Power BI Fundamentals** · Topic: **DAX Basics** · Difficulty: **medium** · Type: **DAX**

## Context

The board asks which share of the completed revenue each product category brings.

## Requirements

- Define `Total Revenue`, `Revenue` (Completed).
- Define `Revenue % of Total = DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_product ) ) )`.

## The graded visual

| | |
|---|---|
| Rows | `dim_product[category]` |
| Values (measures to define) | `Revenue % of Total` |
| Slicers / filters | none |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

