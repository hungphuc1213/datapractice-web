# Track Year-to-Date Revenue

> Course: **Power BI Fundamentals** · Topic: **DAX & Evaluation Context** · Difficulty: **medium** · Type: **DAX**

## Context

At each month-end close, management compares cumulative recognised revenue with the annual plan.

![The finished visual in Power BI Desktop. Run your code: Test 1 gives the same numbers.](/pbi/visual-125.webp)

## Requirements

- `Total Revenue`: sum of `sales_amount`, every order status.
- `Revenue`: the same amount for **Completed** orders only.
- `Revenue YTD`: `Revenue` accumulated since January 1st of the same year, based on `dim_date[date]`.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_date[year]`, `dim_date[month]` |
| Values (measures to define) | `Revenue`, `Revenue YTD` |
| Slicers / filters | none |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

