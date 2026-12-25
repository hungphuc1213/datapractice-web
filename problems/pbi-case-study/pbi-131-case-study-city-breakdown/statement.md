# Capstone 3: Revenue Contribution by City

> Course: **Power BI Fundamentals** · Topic: **Deployment, Governance & Capstone** · Difficulty: **medium** · Type: **DAX**

## Context

The bottom tier shows where revenue is concentrated, so that the CEO can decide which markets receive budget first.

![The finished visual in Power BI Desktop. Run your code: Test 1 gives the same numbers.](/pbi/visual-131.webp)

## Requirements

- `Revenue`: `sales_amount` of Completed orders.
- `City %`: the city's share of `Revenue` across all cities, within 2025.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_customer[city]` |
| Values (measures to define) | `Revenue`, `City %` |
| Slicers / filters | `dim_date[year]` = 2025 |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

