# Monitor the Cancellation Rate

> Course: **Power BI Fundamentals** · Topic: **DAX & Evaluation Context** · Difficulty: **medium** · Type: **DAX**

## Context

Operations monitors order quality by channel. A high cancellation rate points to stock or payment problems.

![The finished visual in Power BI Desktop. Run your code: Test 1 gives the same numbers.](/pbi/visual-121.webp)

## Requirements

- `Total Orders`: number of rows of `fact_orders`.
- `Cancelled Orders`: orders whose status is `Cancelled`.
- `Cancellation Rate`: cancelled orders over **all** orders.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_channel[channel_name]` |
| Values (measures to define) | `Cancellation Rate` |
| Slicers / filters | none |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

