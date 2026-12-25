# Capstone 1: Executive KPI Set

> Course: **Power BI Fundamentals** · Topic: **Deployment, Governance & Capstone** · Difficulty: **medium** · Type: **DAX**

## Context

The CEO needs a one-page **Sales Overview 2025** to prepare next year's budget. The top tier holds four KPI cards, all computed on **Completed** orders. The page filter is year = 2025.

![The finished visual in Power BI Desktop. Run your code: Test 1 gives the same numbers.](/pbi/visual-129.webp)

## Requirements

- `Revenue`: `sales_amount` of Completed orders.
- `Completed Orders`: number of Completed orders.
- `AOV (Completed)`: `Revenue` per completed order.
- `Margin % (Completed)`: (`Revenue` − cost of Completed orders) / `Revenue`, as a fraction.

## The graded visual

| Element | Setting |
|---|---|
| Rows | none (one total row) |
| Values (measures to define) | `Revenue`, `Completed Orders`, `AOV (Completed)`, `Margin % (Completed)` |
| Slicers / filters | `dim_date[year]` = 2025 |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

