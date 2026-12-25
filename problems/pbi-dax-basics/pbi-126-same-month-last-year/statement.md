# Build a Like-for-Like Baseline

> Course: **Power BI Fundamentals** · Topic: **DAX & Evaluation Context** · Difficulty: **medium** · Type: **DAX**

## Context

Sales at UrbanCart are seasonal, so comparing May with April says little. Each month of 2025 needs the same month of 2024 as its baseline.

![The finished visual in Power BI Desktop. Run your code: Test 1 gives the same numbers.](/pbi/visual-126.webp)

## Requirements

- `Total Revenue`: sum of `sales_amount`, every order status.
- `Revenue`: the same amount for **Completed** orders only.
- `Revenue LY`: `Revenue` of the same period one year earlier.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_date[month]` |
| Values (measures to define) | `Revenue`, `Revenue LY` |
| Slicers / filters | `dim_date[year]` = 2025 |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

