# Slicers: Keep One Filter, Drop Another

> Course: **Power BI Fundamentals** · Topic: **Visualization** · Difficulty: **medium** · Type: **DAX**

## Context

The Da Nang store manager uses a page with two slicers: year = 2025 and category = Fashion. She wants Fashion's revenue by month and Fashion's share of all categories in each month.

## Requirements

- Define `Total Revenue` (all statuses): it follows both slicers.
- Define `All Categories = CALCULATE ( [Total Revenue], ALL ( dim_product[category] ) )`: it ignores the category slicer but keeps the year.
- Define `Category Share = DIVIDE ( [Total Revenue], [All Categories] )`.

## The graded visual

| | |
|---|---|
| Rows | `dim_date[month]` |
| Values (measures to define) | `Total Revenue`, `All Categories`, `Category Share` |
| Slicers / filters | `dim_date[year]` = 2025, `dim_product[category]` = Fashion |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

