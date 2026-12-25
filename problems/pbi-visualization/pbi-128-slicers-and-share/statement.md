# Control Slicer Scope with ALL

> Course: **Power BI Fundamentals** · Topic: **Report Design & Interactivity** · Difficulty: **medium** · Type: **DAX**

## Context

The Fashion category manager's page has two slicers: year = 2025 and category = Fashion. The page must also show how much Fashion weighs among all categories each month, so one measure has to ignore the category slicer.

![The finished visual in Power BI Desktop. Run your code: Test 1 gives the same numbers.](/pbi/visual-128.webp)

## Requirements

- `Total Revenue`: sum of `sales_amount`, every order status. It follows both slicers.
- `All Categories`: `Total Revenue` ignoring the category slicer and keeping year and month.
- `Category Share`: `Total Revenue` over `All Categories`.

## The graded visual

| Element | Setting |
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

