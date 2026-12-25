# Report Year-over-Year Growth

> Course: **Power BI Fundamentals** · Topic: **DAX & Evaluation Context** · Difficulty: **medium** · Type: **DAX**

## Context

The annual report opens with one headline: how fast did recognised revenue grow?

![The finished visual in Power BI Desktop. Run your code: Test 1 gives the same numbers.](/pbi/visual-127.webp)

## Requirements

- `Total Revenue`: sum of `sales_amount`, every order status.
- `Revenue`: the same amount for **Completed** orders only.
- `Revenue LY`: `Revenue` of the same period one year earlier.
- `Revenue YoY %`: the change against last year, relative to **last year**, as a fraction.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_date[year]` |
| Values (measures to define) | `Revenue YoY %` |
| Slicers / filters | none |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

