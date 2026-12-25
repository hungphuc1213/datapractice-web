# Segment Orders by Value Tier

> Course: **Power BI Fundamentals** · Topic: **DAX & Evaluation Context** · Difficulty: **medium** · Type: **DAX**

## Context

Sales operations will route high-value orders to a dedicated team. The tiers are `Large` from 5,000,000 VND, `Medium` from 1,000,000 VND and `Small` below.

![The finished visual in Power BI Desktop. Run your code: Test 1 gives the same numbers.](/pbi/visual-118.webp)

## Requirements

- Calculated column `fact_orders[order_size]`: the tier of each order, from `sales_amount`. Readers will use it in slicers.
- `Total Orders`: number of rows of `fact_orders`.
- `Total Revenue`: sum of `sales_amount`, every order status.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `fact_orders[order_size]` |
| Values (measures to define) | `Total Orders`, `Total Revenue` |
| Slicers / filters | none |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

