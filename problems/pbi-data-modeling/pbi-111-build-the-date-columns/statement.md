# Extend the Date Dimension

> Course: **Power BI Fundamentals** · Topic: **Dimensional Modeling** · Difficulty: **medium** · Type: **DAX**

## Context

Finance closes its books by year and quarter, but this version of `dim_date` only has the `date` column (one row per day of 2024-2025, marked as date table).

![The finished visual in Power BI Desktop. Run your code: Test 1 gives the same numbers.](/pbi/visual-111.webp)

## Requirements

- Calculated column `dim_date[year]`: the year of `date`, as a number.
- Calculated column `dim_date[quarter]`: the text `Q1` to `Q4`.
- `Total Revenue`: sum of `sales_amount`, every order status.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_date[year]`, `dim_date[quarter]` |
| Values (measures to define) | `Total Revenue` |
| Slicers / filters | none |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

In this problem `dim_date` only has its `date` column.

