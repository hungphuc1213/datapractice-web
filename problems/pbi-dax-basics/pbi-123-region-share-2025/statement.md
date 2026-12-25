# Compare Regional Share Within a Year

> Course: **Power BI Fundamentals** · Topic: **DAX & Evaluation Context** · Difficulty: **medium** · Type: **DAX**

## Context

The page has a year slicer set to 2025. Regional shares must add up to 100% of 2025, not of the whole history.

![The finished visual in Power BI Desktop. Run your code: Test 1 gives the same numbers.](/pbi/visual-123.webp)

## Requirements

- `Total Revenue`: sum of `sales_amount`, every order status.
- `Revenue`: the same amount for **Completed** orders only.
- `Region %`: the region's share of `Revenue`. The denominator drops the region filter and **keeps** the year.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_customer[region]` |
| Values (measures to define) | `Region %` |
| Slicers / filters | `dim_date[year]` = 2025 |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

